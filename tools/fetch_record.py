#!/usr/bin/env python3
"""Download one published research record by Zenodo DOI or ID. Python 3.10+, standard library."""
import argparse, hashlib, json, re, shutil, sys, tempfile, time, urllib.request
from pathlib import Path

REPO = 'MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research'
TAG = 'v2026.12.21'
INDEX = 'catalog/ranges-' + TAG + '.jsonl'
DIGEST = 'ddb58cea42c192e8b8292282964e7771a3ee0732c2f70e91082034766b0837ea'
RAW = 'https://raw.githubusercontent.com/' + REPO + '/main/'
BASE = 'https://github.com/' + REPO + '/releases/download/' + TAG + '/'

def lookup(number, kind):
    match = re.fullmatch(r'(?:(?:https?://doi.org/)?10\.5281/zenodo\.)?([0-9]{7,10})',number.strip(),re.I)
    if not match:
        raise ValueError('Enter the version DOI or its numeric record ID.')
    rid = match.group(1)
    local = Path(__file__).resolve().parent.parent / INDEX
    if local.is_file():
        payload = local.read_bytes()
    else:
        with urllib.request.urlopen(RAW+INDEX,timeout=40) as fd:
            payload = fd.read(2*1024**2)
    if hashlib.sha256(payload).hexdigest() != DIGEST:
        raise ValueError('The range index does not match this edition. Download the matching reader.')
    rows = [json.loads(line) for line in payload.splitlines()]
    selected = [r for r in rows if r['id']==rid and kind in ('all',r['kind'])]
    if not selected:
        if rid=='25135196':
            raise ValueError('This record has source-only links. Visit https://doi.org/10.5281/zenodo.' + rid)
        raise ValueError('No matching files for this version and file type in ' + TAG)
    return rid, selected

def get_one(row, folder):
    name = row['name']
    if (name in ('','.','..') or re.search(r'[/\\:\x00-\x1f]',name) or
        not re.fullmatch(r'eve-[a-z-]+\.zip',row['volume'])):
        raise ValueError('Unexpected file or volume name')
    target = folder / name
    start, size = row['offset'], row['bytes']
    end = start + size - 1
    if not 0 <= start <= end < row['volume_bytes']:
        raise ValueError('Unexpected byte range')
    if target.is_symlink():
        raise ValueError('Refusing a symbolic link at ' + name)
    if target.exists():
        digest = hashlib.sha256()
        with target.open('rb') as fd:
            for chunk in iter(lambda:fd.read(1024**2),b''):
                digest.update(chunk)
        if digest.hexdigest() != row['sha256']:
            raise ValueError('Different file already exists at ' + str(target))
        print('Already verified',name)
        return
    request = urllib.request.Request(BASE+row['volume'],headers={
        'Range':f'bytes={start}-{end}', 'Accept-Encoding':'identity',
        'User-Agent':'Eve-Research-Archive/1.0'})
    with tempfile.SpooledTemporaryFile(max_size=4*1024**2,dir=folder) as tmp:
        for attempt in range(3):
            try:
                tmp.seek(0)
                tmp.truncate()
                h = hashlib.sha256()
                with urllib.request.urlopen(request,timeout=90) as fd:
                    expected = f"bytes {start}-{end}/{row['volume_bytes']}"
                    if fd.status != 206 or fd.headers.get('Content-Range') != expected:
                        raise ValueError('This connection does not support byte ranges. Use the subject ZIP.')
                    left = size
                    while left:
                        b = fd.read(min(left,1024**2))
                        if not b:
                            raise OSError('Incomplete response')
                        tmp.write(b)
                        h.update(b)
                        left -= len(b)
                if h.hexdigest() != row['sha256']:
                    raise ValueError('Digest mismatch for ' + name)
                break
            except OSError:
                if attempt==2:
                    raise
                time.sleep(2**attempt)
        tmp.seek(0)
        with target.open('xb') as fd:
            shutil.copyfileobj(tmp,fd,1024**2)
    print('Verified',target)

def main():
    if hasattr(sys.stdout,'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('record',help='e.g. 23401221 or 10.5281/zenodo.23401221')
    p.add_argument('--kind',choices=['all','paper','package','support'],default='all')
    p.add_argument('--dest',type=Path,default=Path('Eve-Downloads'))
    p.add_argument('--list',action='store_true',help='Print selection and SHA-256 values without downloading attachments')
    args = p.parse_args()
    rid, rows = lookup(args.record,args.kind)
    if args.list:
        print(json.dumps(rows,ensure_ascii=False,indent=2))
        return
    folder = args.dest / rid
    if folder.is_symlink():
        raise ValueError('Choose a destination without a linked record folder')
    folder.mkdir(exist_ok=True,parents=True)
    print('Version DOI 10.5281/zenodo.'+rid,'·',len(rows),('file' if len(rows)==1 else 'files'),'·',sum(r['bytes'] for r in rows),'bytes')
    if rid=='24426578':
        print('Two Windows distributions are available only at the source deposit.')
    for row in rows:
        get_one(row,folder)

if __name__=='__main__':
    try:
        main()
    except (ValueError,OSError) as exc:
        sys.exit(str(exc))
