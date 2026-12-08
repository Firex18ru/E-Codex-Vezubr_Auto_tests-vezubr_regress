"""Offline grouping of Vezubr failure JSON; standard library only."""
import argparse, hashlib, json, re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

def classify(d):
    err = d.get('error') or d.get('statusDetails') or d.get('statusMessage') or ''
    if isinstance(err, dict): err = ' '.join(str(err.get(k,'')) for k in ('message','trace'))
    err = str(err)
    m = re.search(r"Element '([^']+)' is not (\w+) within \d+s", err)
    element = m.group(1) if m else ''
    page = re.search(r'pages\.([\w.]+) object at', err)
    page = page.group(1) if page else ''
    loc = d.get('failed_locator') or {}
    if not isinstance(loc, dict): loc = {}
    selector = loc.get('xpath') or loc.get('css') or ''
    count = loc.get('count')
    matches = [x for x in (loc.get('matches') or []) if isinstance(x,dict)]
    if m: kind = 'timeout_'+m.group(2)
    else: kind = next((x for x in ('ElementClickInterceptedException','NoSuchElementException','StaleElementReferenceException','ElementNotInteractableException','TimeoutException','AssertionError','HTTPError') if x in err),'unknown')
    if count == 0: evidence = 'zero_matches'
    elif isinstance(count,int) and count > 1: evidence = 'multiple_matches'
    elif matches and not any(x.get('displayed') for x in matches): evidence = 'hidden'
    elif matches and not any(x.get('enabled') for x in matches): evidence = 'disabled'
    else: evidence = 'undetermined'
    url = urlsplit(str(d.get('url') or ''))
    route = re.sub(r'(?<=/)(?:\d+|[0-9a-fA-F-]{36})(?=/|$)', ':id', url.path)
    node = str(d.get('nodeid') or d.get('fullName') or '')
    # Cross-role grouping only when PageObject and exact selector are known.
    key = (kind,evidence,page,element,selector,route) if page and selector else (kind,evidence,node)
    return key, dict(kind=kind,evidence=evidence,page=page,element=element,selector=selector,count=count,visible=sum(x.get('displayed') is True for x in matches),route=route,host=url.hostname or '')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path); p.add_argument('--screens',type=Path); p.add_argument('--out',type=Path,default=Path('repair/failures_summary.md')); a=p.parse_args()
    if not a.folder.is_dir(): p.error('Input directory missing')
    records={}; warnings=[]
    images=sorted(a.screens.rglob('*.png')) if a.screens and a.screens.is_dir() else []
    for f in sorted(a.folder.rglob('*.json')):
        try:
            d=json.loads(f.read_text(encoding='utf-8-sig'))
            if not isinstance(d,dict): raise ValueError('not an object')
            if 'status' in d and d['status'] not in ('failed','broken'): continue
            node=d.get('nodeid') or d.get('fullName')
            if not isinstance(node,str) or not node: raise ValueError('missing nodeid/fullName')
            if not d.get('error') and not d.get('statusDetails') and not d.get('statusMessage'): raise ValueError('missing error')
            key, info=classify(d)
            shots=[str(s) for s in images if s.stem==f.stem or s.stem.startswith(f.stem+'_')]
            row=dict(info,nodeid=node,report=str(f),screens=shots,pytest_nodeid=bool(d.get('nodeid')))
            if node in records: warnings.append(f'Duplicate {node}: selected newest file by mtime; inspect if mixed runs')
            if node not in records or f.stat().st_mtime_ns >= records[node][0]: records[node]=(f.stat().st_mtime_ns,key,row)
        except (ValueError,OSError,TypeError,AttributeError) as e: warnings.append(f'{f.name}: {type(e).__name__}')
    if not records: p.error('No valid failure reports; output unchanged')
    groups=defaultdict(list)
    for _,key,row in records.values(): groups[key].append(row)
    batch=a.out.parent/'batches'; batch.mkdir(parents=True,exist_ok=True)
    lines=['# Failure index (hypotheses)',f'Unique tests: {len(records)}; groups: {len(groups)}; warnings: {len(warnings)}','Only groups listed here are current. No PASS inferred.','']
    for key,rows in sorted(groups.items(),key=lambda x:(-len(x[1]),str(x[0]))):
        gid='G'+hashlib.sha256(json.dumps(key,ensure_ascii=False).encode()).hexdigest()[:12]
        dest=batch/(gid+'.json'); dest.write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
        r=rows[0]; lines.append(f'- {gid}: {len(rows)} | {r["kind"]} | {r["evidence"]} | {r["page"]} | {r["element"]} | {r["route"]} | batches/{dest.name}')
    (a.out.parent/'sorter_warnings.txt').write_text('\n'.join(warnings),encoding='utf-8')
    a.out.write_text('\n'.join(lines)+'\n',encoding='utf-8'); print(f'{len(records)} tests, {len(groups)} groups, {len(warnings)} warnings -> {a.out}')
if __name__=='__main__': main()
