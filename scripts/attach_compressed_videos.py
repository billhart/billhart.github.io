#!/usr/bin/env python3
"""Attach only verified local web copies to the migration's persistent media map."""
import argparse,json,shutil
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__);p.add_argument('report',type=Path);p.add_argument('--project',type=Path,default=Path(__file__).resolve().parents[1]);args=p.parse_args()
records=json.loads(args.report.read_text());target=args.project/'static/media/video';target.mkdir(parents=True,exist_ok=True)
map_path=args.project/'video-map.json';mapping=json.loads(map_path.read_text()) if map_path.exists() else {}
for row in records:
    source=Path(row['output'])
    if not row.get('full_decode_verified') or not source.is_file() or source.stat().st_size!=row['output_bytes'] or row['output_bytes']>=90000000:raise ValueError(f'Unverified output: {source}')
    if not (args.project/'src/content/works'/(row['slug']+'.md')).is_file():raise ValueError(f'Unknown work: {row["slug"]}')
    destination=target/source.name
    shutil.copy2(source,destination)
    mapping[row['slug']]='/media/video/'+source.name
map_path.write_text(json.dumps(mapping,indent=2)+'\n')
print(f'Attached {len(records)} verified copies. Run migrate_all.py to apply metadata.')
