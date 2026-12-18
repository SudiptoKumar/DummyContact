"""Select attested names by country from Onomaverse CC BY 4.0 release. No individual identities."""
import collections,csv,hashlib,json,pathlib,sys,urllib.request
root=pathlib.Path('public/locales');source=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path('/tmp/dummy-rc2');source.mkdir(parents=True,exist_ok=True)
version='v2026.10';urls={f:f'https://github.com/onomaverse/datasets/releases/download/{version}/{f}' for f in ['given-name-frequency.csv','surname-frequency.csv']}
for f,u in urls.items():
 if not (source/f).exists():urllib.request.urlretrieve(u,source/f)
given=collections.defaultdict(lambda:collections.defaultdict(list));family=collections.defaultdict(list)
for r in csv.DictReader(open(source/'given-name-frequency.csv',encoding='utf8')):
 if r['gender'] in ('M','F') and r['name'].strip():given[r['country_code']][r['gender']].append((float(r['pct_in_country']),r['name']))
for r in csv.DictReader(open(source/'surname-frequency.csv',encoding='utf8')):
 if r['name'].strip():family[r['country_code']].append((float(r['pct_in_country']),r['name']))
def top(rows):return list(dict.fromkeys(v for _,v in sorted(rows,reverse=True)))[:80]
coverage={}
for p in sorted(root.glob('*.json')):
 c=p.stem;l=json.loads(p.read_text());m=top(given[c]['M']);w=top(given[c]['F']);s=top(family[c])
 if min(len(m),len(w),len(s))>=4:
  l.update(man=m,woman=w,last=s,nameCoverage='Attested country names',nameSource='Onomaverse '+version)
 elif l['nameCoverage']=='Country locale':
  l['nameSource']='Faker 9.9 country locale'
 else:
  l['nameSource']='Faker related-language locale' if l['nameCoverage']=='Related-language locale' else 'Faker generic locale'
 coverage[c]={'coverage':l['nameCoverage'],'source':l['nameSource'],'male':len(l['man']),'female':len(l['woman']),'surname':len(l['last']),'reason':None if l['nameCoverage'] in ('Country locale','Attested country names') else 'No full country dataset with at least four given names per gender and four surnames in Onomaverse; no dedicated Faker locale configured.'}
 p.write_text(json.dumps(l,ensure_ascii=False,separators=(',',':')))
pathlib.Path('evidence/sources/name-coverage.json').write_text(json.dumps({'release':version,'license':'CC BY 4.0','attribution':'Names data from Onomaverse (https://onomaverse.com/datasets), licensed CC BY 4.0. Subset selected, sorted and trimmed.','sources':{k:{'url':u,'sha256':hashlib.sha256((source/k).read_bytes()).hexdigest()} for k,u in urls.items()},'countries':coverage},ensure_ascii=False,indent=2))
print(collections.Counter(v['coverage'] for v in coverage.values()))
