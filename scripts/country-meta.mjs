import fs from 'node:fs';
const input=JSON.parse(fs.readFileSync('node_modules/world-countries/countries.json','utf8'));
const out={};for(const r of input){out[r.cca2]={name:r.name.common,currency:Object.keys(r.currencies??{}).join(', ')||'Unavailable',language:Object.values(r.languages??{}).join(', ')||'Unavailable',calling:r.idd?.root?(r.idd.root+(r.idd.suffixes?.length===1?r.idd.suffixes[0]:r.idd.root==='+1'?'':'')).replace(/[^+0-9]/g,''):'Unavailable'}}
fs.writeFileSync('src/country-meta.json',JSON.stringify(out));
