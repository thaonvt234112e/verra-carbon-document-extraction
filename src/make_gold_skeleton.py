"""Create blank annotation rows. Existing files are never overwritten."""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / '03_DuLieu'
SCHEMA = json.loads((ROOT/'schema/fields_v0.2.json').read_text('utf8'))
SECOND = ['908_MR','1975_MR','2492_MR','3836_MR','1031_PD']

def read(path):
    with open(path,encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

def skeleton():
    matrix = read(ROOT/'schema/applicability.csv')
    rows = []
    for d in read(DATA/'document_manifest.csv'):
        for rule in matrix:
            if rule[d['document_type']] == '1' or rule['extra_doc'] == d['doc_id']:
                row = {k:d[k] for k in ('doc_id','document_type','template_version')}
                rows.append(dict(row,field=rule['field'],granularity='core'))
    if len(rows)!=215 or len({(r['doc_id'],r['field']) for r in rows})!=215 or len({r['doc_id'] for r in rows})!=17:
        raise ValueError('Expected 215 distinct core rows across 17 documents')
    return rows

def write(path,rows,fields):
    with open(path,'x',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

if __name__=='__main__':
    rows=skeleton()
    write(sys.argv[1] if len(sys.argv)>1 else 'blank_215.csv',rows,SCHEMA['properties'])
    print(len(rows),'blank core rows')
