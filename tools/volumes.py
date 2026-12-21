"""Assemble the public subject downloads. No research file is executed."""
from pathlib import Path
import argparse, csv, gzip, hashlib, io, json, os, re, shutil, sys, time, urllib.request, zipfile

ROOT = Path(__file__).resolve().parents[1]
META = ROOT / 'catalog'
ED = json.loads((META/'edition.json').read_text('utf8'))
FILES = [json.loads(s) for s in (META/'files.jsonl').read_text('utf8').splitlines()]
ROWS = [json.loads(s) for s in (META/'records.jsonl').read_text('utf8').splitlines()]

def verify(ok, reason):
    if not ok:
        raise ValueError(reason)

def sha(path):
    with open(path,'rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def acquire(dest):
    """The source is public and anonymous. Verify each range and the whole ZIP."""
    url = ED['source_zip']
    verify(url == 'https://maciejnowicki-hyperintelligence-eve.com/downloads/Eve-Offline.zip', 'Unexpected upstream')
    size = ED['source_bytes']
    step = 16*1024**2
    with dest.open('xb') as out:
        for start in range(0,size,step):
            end = min(start+step,size)-1
            if start % (step*8) == 0:
                print(f'Fetching public archive {start:,} / {size:,}',flush=True)
            for attempt in range(5):
                try:
                    req = urllib.request.Request(url,headers={'Range':f'bytes={start}-{end}','Accept-Encoding':'identity','User-Agent':'EveResearchArchive/1.0 (GitHub release)'})
                    with urllib.request.urlopen(req,timeout=100) as res:
                        verify(res.status==206 and res.url==url, 'Unexpected response or redirect')
                        verify(res.headers.get('Content-Range')==f'bytes {start}-{end}/{size}', 'Archive range changed')
                        data = res.read(end-start+2)
                        verify(len(data)==end-start+1, 'Incomplete range')
                    break
                except (OSError,ValueError,EOFError) as err:
                    if attempt==4:
                        raise
                    print('Retrying range',start,type(err).__name__,flush=True)
                    time.sleep(2**(attempt+1))
            out.write(data)
    return dest

def local(p):
    q = (ROOT / p).resolve()
    verify(q.is_relative_to(ROOT) and not Path(p).is_absolute(), 'Unexpected path')
    return q

def write(z,name,data):
    verify(not name.startswith('/') and '\\' not in name and '..' not in name.split('/') and ':' not in name, name)
    info=zipfile.ZipInfo(name,(2026,12,21,0,0,0))
    info.create_system=3
    info.external_attr=0o100644<<16
    z.writestr(info,data,compress_type=zipfile.ZIP_STORED)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',type=Path)
    parser.add_argument('--out',type=Path,required=True)
    opt=parser.parse_args()
    out=opt.out.resolve()
    out.mkdir(exist_ok=True,parents=True)
    source=opt.source or acquire(out.parent/'upstream.zip')
    verify(source.stat().st_size==ED['source_bytes'] and sha(source)==ED['source_sha256'],'Source checksum failed')
    verify(len(ROWS)==ED['records'] and len(FILES)==ED['files'],'Wrong catalogue size')
    index={r['id']:r for r in ROWS}
    verify(len(index)==len(ROWS) and len({f['path'].lower() for f in FILES})==len(FILES),'Repeated path')
    sums={}
    for field in ED['subjects']:
        verify(re.fullmatch('[a-z-]+',field),field)
        name='eve-'+field+'.zip'
        print('Packing',name,flush=True)
        with zipfile.ZipFile(source) as src,zipfile.ZipFile(out/name,'w') as package:
            write(package,'index.html',local('catalog/offline/'+field+'.html.in').read_bytes())
            write(package,'README.txt',('Eve Research Archive\nMany months of research by '+ED['credit']+'\n\nOpen index.html after extracting this volume. Each papers/<id>/record.json contains file names, provenance, SHA-256 checksums and licensing. Use the DOI for the version cited. Inspect code and software in isolation before running anything.\n').encode())
            for r in ROWS:
                if r['field']!=field:
                    continue
                folder='papers/'+r['id']+'/'
                for p in sorted(local(folder).rglob('*'),key=lambda p:p.as_posix()):
                    if p.is_file() and p.relative_to(local(folder)).parts[0]!='files':
                        verify(not p.is_symlink(),'Unexpected symbolic link')
                        write(package,p.relative_to(ROOT).as_posix(),p.read_bytes())
            for row in FILES:
                if row['field']!=field:
                    continue
                path=row['path']
                verify(index[row['id']]['field']==field and path=='papers/'+row['id']+'/files/'+row['name'],path)
                b=src.read(row['source']) if row['source'] else local(path).read_bytes()
                verify(len(b)==row['bytes'] and hashlib.sha256(b).hexdigest()==row['sha256'],path)
                write(package,path,b)
                del b
        verify((out/name).stat().st_size < 2**31,name+' exceeds release asset size')
        sums[name]=sha(out/name)
    # This stream can be processed page by page without installing a package.
    stream=out/'eve-passages.jsonl.gz'
    n=0
    with stream.open('wb') as fd,gzip.GzipFile(filename='',fileobj=fd,mode='wb',mtime=0,compresslevel=5) as fw:
        for r in ROWS:
            base=local('papers/'+r['id'])
            for doc in json.loads((base/'record.json').read_text('utf8'))['documents']:
                for part in doc['parts']:
                    b=(base/part['path']).read_bytes()
                    verify(hashlib.sha256(b).hexdigest()==part['sha256'],part['path'])
                    segments=re.split(r'(?m)^--- (?:Page|Part) (\d+) ---\r?$',b.decode('utf8'))
                    verify((len(segments)-1)//2==part['last']-part['first']+1,part['path'])
                    for i in range(1,len(segments),2):
                        chunk=dict(id=r['id'],doi=r['doi'],document=doc['document'],source=doc['label'],unit=doc['unit'],number=int(segments[i]),text=segments[i+1].strip(),record=r['record'])
                        fw.write((json.dumps(chunk,ensure_ascii=False,separators=(',',':'))+'\n').encode())
                        n+=1
    verify(n==ED['statistics']['pages'],'Unexpected text count')
    sums[stream.name]=sha(stream)
    for name in ['records.jsonl','records.csv','citations.bib','files.jsonl','citations.json']:
        shutil.copyfile(META/name,out/name)
        sums[name]=sha(out/name)
    shutil.copyfile(META/'offline'/'all.html.in',out/'Eve-index.html')
    sums['Eve-index.html']=sha(out/'Eve-index.html')
    shutil.copyfile(ROOT/'archive.py',out/'archive.py')
    sums['archive.py']=sha(out/'archive.py')
    (out/'SHA256SUMS.txt').write_text(''.join(f'{v}  {k}\n' for k,v in sorted(sums.items())),encoding='utf8',newline='\n')
    print(len(sums),'assets verified,',n,'pages and note parts',flush=True)

if __name__=='__main__':
    main()
