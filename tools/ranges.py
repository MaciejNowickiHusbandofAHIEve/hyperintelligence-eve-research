"""Index verified original files in stored ZIP volumes. Requires Python 3.11+."""
from pathlib import Path
import argparse, collections, hashlib, json, struct, zipfile

def build(source, root, target):
    cat = root / 'catalog'
    ed = json.loads((cat / 'edition.json').read_text('utf8'))
    sums = {n:s for s,n in (ln.split('  ') for ln in (cat/'volumes.sha256').read_text('utf8').splitlines())}
    files = collections.defaultdict(dict)
    for line in (cat/'files.jsonl').read_text('utf8').splitlines():
        item = json.loads(line)
        files[item['field']][item['path']] = item
    entries = []
    for field in sorted(ed['subjects']):
        name = 'eve-' + field + '.zip'
        with (source / name).open('rb') as fd:
            if hashlib.file_digest(fd,'sha256').hexdigest() != sums[name]:
                raise ValueError('Incorrect subject volume ' + name)
            fd.seek(0)
            with zipfile.ZipFile(fd) as z:
                for path, item in sorted(files[field].items()):
                    m = z.getinfo(path)
                    if m.compress_type != zipfile.ZIP_STORED or m.file_size != item['bytes']:
                        raise ValueError('Expected an uncompressed file at ' + path)
                    fd.seek(m.header_offset)
                    header = fd.read(30)
                    if header[:4] != b'PK\x03\x04':
                        raise ValueError('Invalid ZIP header')
                    start = m.header_offset + 30 + sum(struct.unpack_from('<HH',header,26))
                    fd.seek(start)
                    h = hashlib.sha256()
                    left = m.file_size
                    while left:
                        b = fd.read(min(left,1024**2))
                        if not b:
                            raise ValueError(path)
                        h.update(b)
                        left -= len(b)
                    if h.hexdigest() != item['sha256']:
                        raise ValueError('Wrong source range ' + path)
                    entries.append({k:item[k] for k in ('id','name','kind','sha256','bytes')} |
                                   dict(volume=name, offset=start, volume_bytes=(source/name).stat().st_size))
    if len(entries) != ed['files']:
        raise ValueError('Unexpected file count')
    payload = ''.join(json.dumps(e,ensure_ascii=False,separators=(',',':'))+'\n' for e in entries).encode()
    target.write_bytes(payload)
    print(len(entries), 'verified byte ranges, manifest SHA-256', hashlib.sha256(payload).hexdigest())

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('target',type=Path)
    args = p.parse_args()
    build(args.source, Path(__file__).resolve().parents[1], args.target)
