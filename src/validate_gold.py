"""Audit human annotations. No automatic labels or changes to source files."""
import argparse
from collections import defaultdict
from datetime import date, datetime
from decimal import Decimal
from difflib import SequenceMatcher
from functools import lru_cache
import json
from pathlib import Path
import re
import unicodedata

import fitz
from jsonschema import Draft202012Validator, FormatChecker
from make_gold_skeleton import DATA, ROOT, SCHEMA, SECOND, read, skeleton

CHECK = Draft202012Validator(SCHEMA,format_checker=FormatChecker())
KEY = ('doc_id','field','scope','period','vintage')

def clean(s):
    return ' '.join(unicodedata.normalize('NFKC',s).replace('\u00ad','').split()).casefold()

def supported(quote, text):
    q,t=clean(quote),clean(text)
    if not q:
        return False
    if q in t:
        return True
    if len(q)<24:
        return False
    block=SequenceMatcher(None,q,t,autojunk=False).find_longest_match()
    start=max(0,block.b-block.a)
    part=t[start:start+len(q)]
    return (re.findall(r'\d+',q)==re.findall(r'\d+',part)
            and SequenceMatcher(None,q,part,autojunk=False).ratio()>=0.97)

def interval(s):
    start,end=map(date.fromisoformat,s.split('/'))
    if start>=end:
        raise ValueError('start >= end')
    return start,end

def decode(row):
    if set(row)!=set(SCHEMA['properties']) or None in row.values():
        raise ValueError('CSV columns')
    r={k:v.strip() or None for k,v in row.items()}
    r['note']=r['note'] or ''
    for k in ('page','vintage'):
        if r[k] is not None:
            r[k]=int(r[k])
    if r['value_norm'] is not None:
        r['value_norm']=json.loads(r['value_norm'],parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
    return r

def amounts(text):
    for token in re.findall(r'(?<![\d.])[-+]?\d{1,3}(?:,\d{3})+(?:\.\d+)?(?!\d)|(?<![\d.])[-+]?\d+(?:\.\d+)?(?!\d)',text):
        yield Decimal(token.replace(',',''))

def audit(rows,docs,expected,page_text):
    errors=[]
    keys=set()
    core={}
    spans={}
    vintages=defaultdict(list)
    for n,raw in enumerate(rows,2):
        tag=f"{n} {raw.get('doc_id')} {raw.get('field')}"
        def flag(msg):
            errors.append(f'{tag}: {msg}')
        try:
            r=decode(raw)
            d,f=r['doc_id'],r['field']
            pair=(d,f)
            if pair not in expected:
                flag('outside matrix')
                continue
            m=docs[d]
            if any(r[k]!=m[k] for k in ['template_version','document_type']):
                flag('wrong template or type')
            main=r['granularity']=='core'
            if main:
                if pair in core:
                    flag('duplicate core')
                core[pair]=r
            key=tuple(r[k] for k in KEY)
            if key in keys:
                flag('duplicate key')
            keys.add(key)
            bad=next(CHECK.iter_errors(r),None)
            if bad:
                flag(f'{bad.json_path} {bad.message}')
                continue
            if r['status']=='not_applicable':
                flag('not_applicable outside scoring matrix only')
            if datetime.fromisoformat(r["annotated_at"].replace("Z","+00:00")).tzinfo is None:
                flag("timezone required")
            numeric=f.startswith('er_')
            if main and (r['vintage'] is not None or r['scope']!='project'):
                flag('core requires project and no vintage')
            if not main and r['scope']=='project' and r['vintage'] is None:
                flag('detail requires PA/CPA or vintage')
            period=r['period']
            span=interval(period) if period and period!='annual' else None
            if numeric:
                if f=='er_exante_annual':
                    if period!='annual':
                        flag('annual expected')
                else:
                    if not span:
                        flag('monitoring period required')
                    if main and m['monitoring_start'] and period!=m['monitoring_start']+'/'+m['monitoring_end']:
                        flag('core period differs from MR')
            if r['vintage'] is not None and (not span or {x.year for x in span}!={r['vintage']}):
                flag('vintage year')
            page=r['page']
            if page and page>int(m['pdf_pages']):
                flag('page out of range')
            elif r['quote'] and (not page or not supported(r['quote'],page_text(d,page))):
                flag('quote not on page')
            if r['status']!='found':
                continue
            value=r['value_norm']
            if f=='project_id' and not re.search(r'(?<![0-9])'+re.escape(value[3:])+r'(?![0-9])',r['quote']):
                flag('project ID absent from quote')
            if numeric:
                if Decimal(str(value)) not in amounts(r['quote']):
                    flag('amount absent from quote')
                if r['vintage'] and r['scope']=='project' and span:
                    vintages[pair].append((*span,Decimal(str(value))))
            if main and f in ('crediting_period','monitoring_period'):
                spans[pair]=interval(value['start']+'/'+value['end'])
        except (ValueError,TypeError,KeyError,IndexError,OSError,RuntimeError) as exc:
            flag(str(exc))
    for pair in sorted(expected-core.keys()):
        errors.append(f'{pair}: missing core')
    for d,m in docs.items():
        mon=spans.get((d,'monitoring_period'))
        credit=spans.get((d,'crediting_period')) or spans.get((d.split('_')[0]+'_PD','crediting_period'))
        if mon:
            for field in ('er_expost_net','er_exante_period'):
                r=core.get((d,field))
                if r and r.get('period')!='/'.join(x.isoformat() for x in mon):
                    errors.append(d+' '+field+': inconsistent monitoring period')
        if mon and credit and not (credit[0]<=mon[0]<mon[1]<=credit[1]):
            errors.append(d+': monitoring outside crediting')
        if mon and m['monitoring_start'] and mon!=interval(m['monitoring_start']+'/'+m['monitoring_end']):
            errors.append(d+': monitoring differs from manifest')
    for pair,items in vintages.items():
        c=core.get(pair,{})
        if c.get('status')!='found' or not isinstance(c.get('value_norm'),(int,float)):
            continue
        try:
            a,b=interval(c['period'])
        except (TypeError,ValueError,AttributeError):
            continue
        items.sort()
        if any(x<a or y>b for x,y,_ in items):
            errors.append(f'{pair}: vintage outside period')
        gaps=[(v[0]-u[1]).days for u,v in zip(items,items[1:])]
        if any(g<=0 for g in gaps):
            errors.append(f'{pair}: overlapping vintage')
        if items[0][0]==a and items[-1][1]==b and all(g==1 for g in gaps):
            if sum(x[2] for x in items)!=Decimal(str(c['value_norm'])):
                errors.append(f'{pair}: vintage sum')
    return errors

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('csv')
    parser.add_argument('--root',type=Path,default=DATA/'pilot_v0')
    parser.add_argument('--second',action='store_true')
    parser.add_argument('--structure',action='store_true')
    parser.add_argument('--times',type=Path)
    a=parser.parse_args()
    docs={d['doc_id']:d for d in read(DATA/'document_manifest.csv') if not a.second or d['doc_id'] in SECOND}
    expected={(r['doc_id'],r['field']) for r in skeleton() if r['doc_id'] in docs}
    rows=read(a.csv)
    @lru_cache(maxsize=806)
    def page_text(d,page):
        path=(a.root/docs[d]['file_path']).resolve()
        if not path.is_relative_to(a.root.resolve()):
            raise ValueError('invalid path')
        with fitz.open(path) as pdf:
            return pdf[page-1].get_text()
    if a.structure:
        pairs=[(r['doc_id'],r['field']) for r in rows if r['granularity']=='core']
        if set(pairs)!=expected or len(pairs)!=len(expected):
            raise SystemExit('Invalid skeleton')
        print('STRUCTURE ONLY:',len(pairs),'core')
        return 0
    errors=audit(rows,docs,expected,page_text)
    if not a.times:
        errors.append('Missing --times')
    else:
        times=read(a.times)
        for d in docs:
            log=[r for r in times if r['doc_id']==d]
            if len(log)!=1 or not re.fullmatch(r'\d+(?:\.\d+)?',log[0]['minutes']) or float(log[0]['minutes'])<=0 or not log[0]['annotator'] or any(r['annotator']!=log[0]['annotator'] for r in rows if r['doc_id']==d):
                errors.append(d+': check minutes and annotator')
    for e in errors:
        print(e)
    print(len(errors),'errors')
    return int(bool(errors))

if __name__=='__main__':
    raise SystemExit(main())
