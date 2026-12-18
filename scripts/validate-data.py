import collections,gzip,json,pathlib,re
root=pathlib.Path('public/data')
m=json.loads((root/'manifest.json').read_text())
def norm(v):return re.sub('[^A-Z0-9]','',v.upper())
def read(p):
 with gzip.open(p,'rt',encoding='utf8') as f:return json.load(f)
# Group by two-character reverse prefix; cache small country packs once.
expected_by_group=collections.defaultdict(dict);totals=collections.Counter()
for code,c in m['countries'].items():
 for group,bytes_ in c['packs'].items():
  path=root/'countries'/code/(group+'.pack');assert path.stat().st_size==bytes_
  for pre,rows in read(path).items():
   count,size=c['shards'][pre];assert len(rows)==count
   # exact canonical logical shard byte size remains from rc.1
   assert len(json.dumps(rows,ensure_ascii=False,separators=(',',':')).encode())==size
   seen=set();expected=expected_by_group[pre[:2]].setdefault(pre,collections.defaultdict(set))
   for row in rows:
    k=norm(row[0]);assert k[:3]==pre and len(row)==6 and row[1]
    distinct=(k,row[1].casefold(),row[2].casefold(),row[3]);assert distinct not in seen
    seen.add(distinct);expected[k].add(code)
   totals[code]+=len(rows)
reverse_keys=0
for group,expected in expected_by_group.items():
 rev=read(root/'reverse'/(group+'.pack'))
 assert {p:{k:set(v) for k,v in rows.items()} for p,rows in rev.items()}==expected,(group,'reverse mismatch')
 reverse_keys+=sum(len(x) for x in rev.values())
assert dict(totals)=={c:v['count'] for c,v in m['countries'].items()}
assert 'AE' not in totals and m['excluded'].get('AE',0)>0
assert len(json.loads(pathlib.Path('public/catalog/AE-places.json').read_text()))>=7
print('PASS',len(totals),'searchable countries;',sum(totals.values()),'records;',len(expected_by_group),'reverse packs;',reverse_keys,'normalized postal keys; AE excluded',m['excluded']['AE'])
