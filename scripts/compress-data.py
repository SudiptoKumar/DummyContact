#!/usr/bin/env python3
"""Losslessly merge rc.1 JSON shards into deterministic gzip bundles."""
import collections,gzip,hashlib,json,pathlib,shutil
root=pathlib.Path('public/data')
m=json.loads((root/'manifest.json').read_text())
if m.get('format')=='gzip-prefix-v2':
 print('Already compressed');raise SystemExit(0)
temp=root.with_name('data-next')
if temp.exists(): shutil.rmtree(temp)
temp.mkdir()
old_files=list(root.rglob('*.json'));old_bytes=sum(p.stat().st_size for p in old_files)
def write(path,obj):
 path.parent.mkdir(parents=True,exist_ok=True)
 b=json.dumps(obj,ensure_ascii=False,separators=(',',':')).encode()
 path.write_bytes(gzip.compress(b,compresslevel=6,mtime=0))
 assert json.loads(gzip.decompress(path.read_bytes()))==obj
 return path.stat().st_size
def digest(data):return hashlib.sha256(data).hexdigest()
def merge_country(code,info):
 groups=collections.defaultdict(dict)
 for pre,(count,size) in info['shards'].items():
  p=root/'countries'/code/(pre+'.json');b=p.read_bytes();rows=json.loads(b)
  assert len(b)==size and len(rows)==count
  group='all' if info['count']<=5000 else pre[:2]
  groups[group][pre]=rows
 packed={}
 for group,obj in groups.items():
  p=temp/'countries'/code/(group+'.pack');size=write(p,obj)
  packed[group]=size
  recovered=json.loads(gzip.decompress(p.read_bytes()))
  for pre,rows in recovered.items():
   original=(root/'countries'/code/(pre+'.json')).read_bytes()
   equivalent=json.dumps(rows,ensure_ascii=False,separators=(',',':')).encode()
   assert digest(original)==digest(equivalent),(code,pre)
 info['packs']=packed
for c,info in m['countries'].items():merge_country(c,info)
reverse=collections.defaultdict(dict)
for p in sorted((root/'reverse').glob('*.json')):
 reverse[p.stem[:2]][p.stem]=json.loads(p.read_bytes())
for group,obj in reverse.items():
 p=temp/'reverse'/(group+'.pack');write(p,obj)
 for pre,v in json.loads(gzip.decompress(p.read_bytes())).items():
  assert digest((root/'reverse'/(pre+'.json')).read_bytes())==digest(json.dumps(v,ensure_ascii=False,separators=(',',':')).encode())
# Manifest keeps original logical prefix counts/sizes and adds packed byte sizes.
m['format']='gzip-prefix-v2';(temp/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':')))
files=list(temp.rglob('*'));files=[f for f in files if f.is_file()]
stats={'original_json_files':len(old_files),'original_json_bytes':old_bytes,'files':len(files),'bytes':sum(f.stat().st_size for f in files),'packs':len(files)-1,'reverse_packs':len(reverse),'country_packs':len(files)-1-len(reverse),'largest':[[str(p.relative_to(temp)),p.stat().st_size] for p in sorted(files,key=lambda p:p.stat().st_size,reverse=True)[:15]],'lossless_prefix_sha256_comparison':'PASS','countries':len(m['countries']),'records':sum(c['count'] for c in m['countries'].values())}
pathlib.Path('evidence/compression-stats.json').write_text(json.dumps(stats,indent=2));shutil.rmtree(root);temp.rename(root)
print(json.dumps(stats,indent=2))
