import fs from 'node:fs';import {countryRows,reverseRows} from './pack-reader.mjs';
const m=JSON.parse(fs.readFileSync('public/data/manifest.json')), meta=JSON.parse(fs.readFileSync('src/country-meta.json'));
const norm=v=>v.toUpperCase().replace(/[^A-Z0-9]/g,'');
const tier=c=>'US GB CA AU DE FR NL CH SE NO DK IE NZ SG JP'.split(' ').includes(c)?0:'BE AT ES IT PT FI PL CZ KR AE SA QA KW IL ZA MX BR IN'.split(' ').includes(c)?1:2;
const reverse=reverseRows('902')['90210'];
const matches=reverse.flatMap(code=>countryRows(m,code,'902').filter(p=>norm(p[0])==='90210').map(place=>({code,place}))).sort((a,b)=>tier(a.code)-tier(b.code)||Number(b.code==='US')-Number(a.code==='US')||meta[a.code].name.localeCompare(meta[b.code].name)||a.place[1].localeCompare(b.place[1]));
const seen=new Set(),first=[],rest=[];for(const m of matches){(seen.has(m.code)?rest:first).push(m);seen.add(m.code)}
fs.mkdirSync('public/catalog',{recursive:true});for(const [c,v] of Object.entries(m.countries))fs.writeFileSync('public/catalog/'+c+'.json',JSON.stringify(v));
const data={version:m.version,countries:Object.keys(m.countries),prefixes:[...new Set(Object.values(m.countries).flatMap(c=>Object.keys(c.shards)))].sort(),smallCountries:Object.keys(m.countries).filter(c=>m.countries[c].count<=5000),matches:[...first,...rest],default:matches.find(m=>m.code==='US'&&m.place[1]==='Beverly Hills'),locale:JSON.parse(fs.readFileSync('public/locales/US.json')),reference:new Date().toISOString().slice(0,10)};
fs.writeFileSync('src/bootstrap.json',JSON.stringify(data));
