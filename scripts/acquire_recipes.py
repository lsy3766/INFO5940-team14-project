"""Inspect locally downloaded, licensed source metadata without fabricating a corpus.

The output is a candidate report only. Per-record source/metric review is required
before any candidate becomes an eligible application recipe.
"""
import argparse,json,hashlib
from pathlib import Path

def inspect(metadata_path,english_path):
    raw=Path(metadata_path).read_bytes()
    rows=[json.loads(line) for line in raw.decode().splitlines()]
    english={r['id']:r for r in map(json.loads,Path(english_path).read_text().splitlines())}
    strict=[]
    for r in rows:
        if (r['id'] in english and r.get('servings') and 1<=r['servings']<=10
            and r['category'] in ('breakfast','lunch','dinner')
            and all(i['qty'] is not None and i['unit'] in ('g','kg','ml','l','pcs') for i in r['ingredients'])
            and all(r['time_min'].get(k) is not None for k in ('prep','cook'))):strict.append(r)
    return {'metadata_sha256':hashlib.sha256(raw).hexdigest(),'inspected':len(rows),
            'strict_candidates':len(strict),'chinese_candidates':sum(r['cuisine']=='chinese' for r in strict),
            'candidate_ids':[r['id'] for r in strict], 'accepted_application_recipes':0,
            'warning':'Mechanical prefilter only; not per-record approval, translation verification, complete ingredient alignment or source-term acceptance.'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('metadata');p.add_argument('english');a=p.parse_args()
    print(json.dumps(inspect(a.metadata,a.english),indent=2))
