#!/usr/bin/env python3
"""Build deterministic compact postal shards from official GeoNames archives."""
import argparse, collections, hashlib, json, pathlib, re, shutil, urllib.request, zipfile
p=argparse.ArgumentParser()
p.add_argument('--download',action='store_true');p.add_argument('--source',default='/tmp/dummy-data')
a=p.parse_args(); source=pathlib.Path(a.source); source.mkdir(parents=True,exist_ok=True)
names=['allCountries.zip','GB_full.csv.zip','CA_full.csv.zip','NL_full.csv.zip']
if a.download:
 for name in names:
  with urllib.request.urlopen('https://download.geonames.org/export/zip/'+name,timeout=180) as response, open(source/name,'wb') as out: shutil.copyfileobj(response,out)
root=pathlib.Path('public/data'); temp=root.with_name('data-next')
if temp.exists(): shutil.rmtree(temp)
temp.mkdir(); (temp/'reverse').mkdir(); (temp/'countries').mkdir()
def write(path,obj):
 path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')),encoding='utf8')
def norm(code): return re.sub('[^A-Z0-9]','',code.upper())
def prefix(code): return norm(code)[:3]
records=collections.defaultdict(dict); raw=collections.Counter(); rejected=collections.Counter(); hashes={}
for name in names:
 f=source/name
 with open(f,'rb') as inp: hashes[name]=hashlib.file_digest(inp,'sha256').hexdigest()
 with zipfile.ZipFile(f) as z, z.open(z.namelist()[0]) as t:
  for line in t:
   row=line.decode('utf8').rstrip('\r\n').split('\t')
   if len(row)!=12: continue
   c,code,place,admin,region,_,_,_,_,lat,lon,_=row
   raw[c]+=1
   if name=='allCountries.zip' and c in ('GB','CA','NL'): continue
   if c=='AE': rejected[c]+=1;continue
   k=norm(code)
   if not k or not place or not re.fullmatch('[A-Z]{2}',c): rejected[c]+=1;continue
   try:
    lat,lon=round(float(lat),4),round(float(lon),4)
    if not (-90<=lat<=90 and -180<=lon<=180): raise ValueError()
   except ValueError: lat=lon=None
   key=(k,place.casefold(),admin.casefold(),region)
   records[c].setdefault(key,[code,place,admin,region,lat,lon])
reverse=collections.defaultdict(dict); countries={}; counts={}
for c, rows in sorted(records.items()):
 shards=collections.defaultdict(list)
 for row in rows.values(): shards[prefix(row[0])].append(row)
 sample=None; states={}; info={}
 for k, arr in sorted(shards.items()):
  arr.sort(key=lambda r:(norm(r[0]),r[1],r[2],r[3]))
  path=temp/'countries'/c/(k+'.json');write(path,arr)
  info[k]=[len(arr),path.stat().st_size]
  for row in arr:
   n=norm(row[0]); v=reverse[k].setdefault(n,[])
   if c not in v:v.append(c)
   if c=='US' and row[3]: states.setdefault(row[3],row)
  if sample is None:sample=arr[0]
  if c=='US':
   for row in arr:
    if row[0]=='90210' and row[1]=='Beverly Hills':sample=row
 countries[c]={'count':len(rows),'shards':info,'example':sample,'states':states,'coverage':'Full-code dataset' if c in ('GB','CA','NL') else 'Dataset coverage'}
 counts[c]=len(rows)
for k, entries in sorted(reverse.items()):write(temp/'reverse'/(k+'.json'),entries)
version=hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest()[:16]
write(temp/'manifest.json',{'version':version,'countries':countries,'sources':hashes,'excluded':dict(rejected)})
files=list(temp.rglob('*.json'))
stats={'version':version,'raw':dict(raw),'counts':counts,'excluded':dict(rejected),'files':len(files),'bytes':sum(f.stat().st_size for f in files),'largest':[[str(f.relative_to(temp)),f.stat().st_size] for f in sorted(files,key=lambda x:x.stat().st_size,reverse=True)[:15]],'sources':hashes}
write(pathlib.Path('evidence/data-stats.json'),stats)
if root.exists():shutil.rmtree(root)
temp.rename(root)
print(json.dumps({k:v for k,v in stats.items() if k not in ('raw','counts')},indent=2));print('countries',len(counts),'records',sum(counts.values()))
