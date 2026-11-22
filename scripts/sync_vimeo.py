#!/usr/bin/env python3
"""Enrich a yt-dlp flat playlist using public Vimeo oEmbed, retaining failures."""
import concurrent.futures, json, sys, urllib.request, urllib.parse
from pathlib import Path
p=Path(sys.argv[1] if len(sys.argv)>1 else 'sources/vimeo.json')
data=json.loads(p.read_text())
def enrich(entry):
    if not entry: return entry
    url='https://vimeo.com/api/oembed.json?'+urllib.parse.urlencode({'url':'https://vimeo.com/'+str(entry['id'])})
    try:
        with urllib.request.urlopen(url,timeout=20) as response: meta=json.load(response)
        return {**entry, 'title':meta.get('title',entry['title']), 'description':meta.get('description',''), 'thumbnail':meta.get('thumbnail_url'), 'upload_date':meta.get('upload_date','')[:10].replace('-',''), 'metadata_status':'oembed'}
    except Exception as exc:
        print(f"{entry['id']}: {exc}",file=sys.stderr)
        return {**entry,'metadata_status':'flat-only'}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: data['entries']=list(pool.map(enrich,data['entries']))
p.write_text(json.dumps(data,indent=2))
print(json.dumps({'entries':len(data['entries']),'enriched':sum(e.get('metadata_status')=='oembed' for e in data['entries'])}))
