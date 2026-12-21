#!/usr/bin/env python3
"""Find, retrieve and check research using the Python standard library (3.10+)."""
import argparse, hashlib, json, os, re, shutil, sys, time, unicodedata, urllib.request, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = 'https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/'
URL = 'https://raw.githubusercontent.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/v2026.12.21/'
CAT = HERE/'catalog'

def folded(text):
    return ''.join(x for x in unicodedata.normalize('NFKD',text.casefold()) if not unicodedata.combining(x))

def fingerprint(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024**2),b''):
            h.update(b)
    return h.hexdigest()

def search(args):
    terms = folded(args.query).split()
    if not terms:
        raise ValueError('Specify at least one word.')
    path = CAT/'records.jsonl'
    if not path.is_file():
        path=HERE/'records.jsonl'
    if not path.is_file():
        raise ValueError('Use a clone or save records.jsonl next to this script.')
    hits=[]
    for line in path.read_text('utf8').splitlines():
        r=json.loads(line)
        if args.field and r['field']!=args.field:
            continue
        lead=folded(' '.join([r['title'],r['heading'],*r['keywords'],r['doi'],r['id'],*r['topic_labels'].values()]))
        meta=lead+' '+folded(' '.join([r['summary'],r['subject'],*r['authors']]))
        score=sum(4*int(t in lead)+int(t in meta) for t in terms)
        snippet=r['summary']
        if not all(t in meta for t in terms):
            if not args.full:
                continue
            best=None
            for doc in sorted((HERE/'papers'/r['id']/'text').glob('*.txt')):
                parts=re.split(r'(?m)^--- ((?:Page|Part) \d+) ---$',doc.read_text('utf8'))
                for i in range(1,len(parts),2):
                    s=' '.join(parts[i+1].split())
                    norm=folded(s)
                    if all(t in norm for t in terms):
                        pos=max(0,norm.find(terms[0])-80)
                        best=doc.name+' · '+parts[i]+' · '+s[pos:pos+280]
                        break
                if best:
                    break
            if not best:
                continue
            snippet=best
        hits.append((score,dict(id=r['id'],heading=r['heading'],doi=r['doi'],record=r['record'],text=r.get('text'),excerpt=snippet)))
    hits.sort(key=lambda t:-t[0])
    rows=[row for _,row in hits[:args.limit]]
    if args.json:
        print(json.dumps(rows,ensure_ascii=False,indent=2))
    else:
        for r in rows:
            print(r['heading'],r['doi'],r['excerpt'],r['record'],'',sep='\n')
        print(len(hits),'matches')

def download(name,target,expected):
    if target.exists():
        if target.is_file() and fingerprint(target)==expected:
            return
        raise ValueError(f'Another file already exists at {target}. Choose a fresh folder.')
    tmp=target.with_name(target.name+'.part')
    for attempt in range(4):
        offset=tmp.stat().st_size if tmp.exists() else 0
        if offset and fingerprint(tmp)==expected:
            break
        req=urllib.request.Request(BASE+name,headers={'Range':f'bytes={offset}-'} if offset else {})
        try:
            with urllib.request.urlopen(req,timeout=100) as response:
                append=response.status==206 and offset>0
                if append and not response.headers.get('Content-Range','').startswith(f'bytes {offset}-'):
                    raise ValueError('Wrong byte range')
                with tmp.open('ab' if append else 'wb') as out:
                    shutil.copyfileobj(response,out,1024**2)
            if fingerprint(tmp)==expected:
                break
        except OSError:
            if attempt==3:
                raise
            time.sleep(2**attempt)
    if fingerprint(tmp)!=expected:
        raise ValueError('Checksum mismatch for '+name)
    tmp.replace(target)

def fetch(args):
    """The release contains only stored ZIP members. No downloaded software is run."""
    root=Path(args.dest)
    root.mkdir(exist_ok=True,parents=True)
    with urllib.request.urlopen(BASE+'SHA256SUMS.txt',timeout=40) as fd:
        hashes={line.split('  ',1)[1]:line[:64] for line in fd.read(50000).decode().splitlines() if re.fullmatch(r'[0-9a-f]{64}  [\w.-]+',line)}
    volumes=[k for k in sorted(hashes) if re.fullmatch(r'eve-[a-z-]+\.zip',k)]
    if not volumes:
        raise ValueError('No subject files found')
    if args.target=='all':
        names=volumes
    elif args.target=='text':
        names=['eve-passages.jsonl.gz','records.jsonl','citations.bib']
    else:
        names=['eve-'+args.target+'.zip']
        if names[0] not in volumes:
            raise ValueError('Use all, text or one of '+', '.join(k[4:-4] for k in volumes))
    for name in names:
        print('Checking',name,flush=True)
        download(name,root/name,hashes[name])
    if args.target=='all':
        target=root/'Eve-Research-2026-12-21.zip'
        if target.exists():
            print('Verified all subject ZIPs. Existing combined ZIP left unchanged.')
            return
        for name in ['Eve-index.html','records.jsonl','files.jsonl','citations.bib','records.csv']:
            download(name,root/name,hashes[name])
        print('Combining into one searchable ZIP. Keep 3 GB free for this step.',flush=True)
        dst=target.with_suffix('.zip.part')
        seen=set()
        with zipfile.ZipFile(dst,'w',allowZip64=True) as out:
            out.write(root/'Eve-index.html','index.html')
            for n in ['records.jsonl','files.jsonl','records.csv','citations.bib']:
                out.write(root/n,'catalog/'+n)
            for name in names:
                with zipfile.ZipFile(root/name) as src:
                    for m in src.infolist():
                        p=m.filename
                        if not p.startswith('papers/'):
                            continue
                        if '..' in p.split('/') or '\\' in p or ':' in p or p.lower() in seen:
                            raise ValueError('Unsafe or duplicate path')
                        seen.add(p.lower())
                        with src.open(m) as a,out.open(p,'w',force_zip64=m.file_size>=2**31) as b:
                            shutil.copyfileobj(a,b,1024**2)
        with zipfile.ZipFile(dst) as z:
            for line in (root/'files.jsonl').read_text('utf8').splitlines():
                row=json.loads(line)
                with z.open(row['path']) as f:
                    h=hashlib.sha256()
                    for b in iter(lambda:f.read(1024**2),b''):
                        h.update(b)
                if h.hexdigest()!=row['sha256']:
                    raise ValueError('File mismatch '+row['path'])
        dst.replace(target)
        print('Verified',target)

def main():
    if hasattr(sys.stdout,'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    p=argparse.ArgumentParser(description=__doc__)
    cmd=p.add_subparsers(dest='operation',required=True)
    s=cmd.add_parser('search')
    s.add_argument('query')
    s.add_argument('--json',action='store_true')
    s.add_argument('--full',action='store_true',help='Also search text in the local repository.')
    s.add_argument('--field')
    s.add_argument('--limit',type=int,default=10)
    f=cmd.add_parser('fetch')
    f.add_argument('target',help='all, text, or subject slug')
    f.add_argument('--dest',default='Eve-Downloads')
    args=p.parse_args()
    if args.operation=='search':
        search(args)
    else:
        fetch(args)

if __name__=='__main__':
    main()
