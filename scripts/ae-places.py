"""Extract only emirate capital places from the GeoNames gazetteer, never grid identifiers."""
import hashlib,json,pathlib,urllib.request,zipfile,sys
url='https://download.geonames.org/export/dump/AE.zip'
p=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path('/tmp/dummy-rc2/AE-gazetteer.zip')
if not p.exists():p.parent.mkdir(parents=True,exist_ok=True);urllib.request.urlretrieve(url,p)
emirates={'01':'Abu Dhabi','02':'Ajman','03':'Dubai','04':'Fujairah','05':'Ras Al Khaimah','06':'Sharjah','07':'Umm Al Quwain'}
rows={}
with zipfile.ZipFile(p) as z:
 for l in z.open('AE.txt'):
  r=l.decode().rstrip('\r\n').split('\t')
  if r[6]=='P' and r[7] in ('PPLA','PPLC') and r[10] in emirates:
   rows[r[10]]=['',r[1],emirates[r[10]],r[10],float(r[4]),float(r[5])]
assert len(rows)==7
pathlib.Path('public/catalog/AE-places.json').write_text(json.dumps(list(sorted(rows.values(),key=lambda r:r[3])),ensure_ascii=False,separators=(',',':')))
pathlib.Path('evidence/sources/ae-source.json').write_text(json.dumps({'url':url,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'places':len(rows),'emirateSource':'https://u.ae/en/about-the-uae/the-seven-emirates','postal':'No postal codes generated; GeoNames grid IDs excluded'},indent=2))
