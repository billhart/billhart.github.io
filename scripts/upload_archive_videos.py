#!/usr/bin/env python3
"""Copy the verified web videos to the billh.art R2 bucket."""
import argparse
import base64
from getpass import getpass
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BUCKET = 'billhart-media'


def load_uploads():
    video_map = json.loads((ROOT / 'video-map.json').read_text())
    manifest = json.loads((ROOT / 'archive-video-objects.json').read_text())
    if set(video_map.values()) != set(manifest):
        raise ValueError('The upload manifest must match video-map.json')
    for url, expected in manifest.items():
        if not re.fullmatch(r'/media/video/[a-z0-9-]+\.mp4', url):
            raise ValueError(f'Unexpected archive video path: {url}')
        key = url.lstrip('/')
        file = ROOT / 'static' / key
        if file.stat().st_size != expected['bytes']:
            raise ValueError(f'Unexpected file size: {file}')
        with file.open('rb') as source:
            md5 = hashlib.file_digest(source, 'md5').hexdigest()
        if md5 != expected['md5']:
            raise ValueError(f'File differs from the verified archive copy: {file}')
        yield key, file, expected


def upload(uploads, account_id):
    try:
        import boto3
        from botocore.config import Config
        from botocore.exceptions import ClientError
    except ImportError:
        raise SystemExit('Install the uploader dependency with .venv/bin/python -m pip install boto3')
    if not sys.stdin.isatty():
        raise SystemExit('Run this command in your own Terminal to enter the R2 credentials securely.')

    access_key = getpass('R2 Access Key ID: ').strip()
    secret_key = getpass('R2 Secret Access Key: ').strip()
    if not access_key or not secret_key:
        raise ValueError('Both R2 S3 credentials are required.')
    s3 = boto3.client(
        's3', region_name='auto', endpoint_url=f'https://{account_id}.r2.cloudflarestorage.com',
        aws_access_key_id=access_key, aws_secret_access_key=secret_key,
        config=Config(request_checksum_calculation='when_required', retries={'mode': 'standard'}),
    )
    for key, file, expected in uploads:
        try:
            with file.open('rb') as body:
                s3.put_object(
                    Bucket=BUCKET, Key=key, Body=body, ContentLength=expected['bytes'],
                    ContentMD5=base64.b64encode(bytes.fromhex(expected['md5'])).decode('ascii'),
                    ContentType='video/mp4', CacheControl='public, max-age=86400', IfNoneMatch='*',
                )
        except ClientError as error:
            if error.response['ResponseMetadata']['HTTPStatusCode'] != 412:
                raise
            existing = s3.head_object(Bucket=BUCKET, Key=key)
            if (existing['ETag'].strip('"') != expected['md5']
                    or existing['ContentLength'] != expected['bytes']
                    or existing.get('ContentType') != 'video/mp4'):
                raise SystemExit(f'{key} already exists with different content or metadata. Review it in Cloudflare before retrying.')
            print(f'Already uploaded: {key}', flush=True)
        else:
            print(f'Uploaded: {key}', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--upload', metavar='ACCOUNT_ID', help='Upload to billhart-media, prompting for R2 S3 credentials')
    args = parser.parse_args()
    uploads = list(load_uploads())
    size = sum(obj['bytes'] for _, _, obj in uploads)
    print(f'{len(uploads)} verified files ({size / 1e6:.1f} MB) for {BUCKET}/media/video/', flush=True)
    if args.upload:
        if not re.fullmatch(r'[a-f0-9]{32}', args.upload):
            parser.error('Provide the 32-character hexadecimal Cloudflare Account ID.')
        upload(uploads, args.upload)
        print('Run npm run media:check to verify playback through media.billh.art.')
    else:
        print('To copy these files to R2, run again with --upload ACCOUNT_ID.')


if __name__ == '__main__':
    main()
