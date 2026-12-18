import fs from 'node:fs';import {generate} from '../src/engine.ts';import {sections} from '../src/schema.ts';
const bootstrap=JSON.parse(fs.readFileSync('src/bootstrap.json'));const meta=JSON.parse(fs.readFileSync('src/country-meta.json'));
const m=bootstrap.default,c=generate(m.code,m.place,bootstrap.locale,meta[m.code],'America/Los_Angeles','dummycontact-initial|'+bootstrap.version+'|2',0,bootstrap.reference,'random');
const esc=v=>String(v).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
const copyIcon=fs.readFileSync('node_modules/lucide/icons/copy.svg','utf8').replace('<svg','<svg aria-hidden="true"');
const symbol='<span class="copy-symbol">'+copyIcon+'</span>';
const field=(label,value)=>'<button class="field" type="button" aria-label="'+esc('Copy '+label+': '+value)+'"><span class="field-label">'+esc(label)+'</span><span class="field-value">'+esc(value)+'</span>'+symbol+'</button>';
const avatar=c.name.split(' ').map(s=>s[0]).slice(0,2).join('').toUpperCase();
const identity='<button class="identity card" type="button" aria-label="'+esc('Copy full name: '+c.name)+'"><span class="avatar">'+esc(avatar)+'</span><span class="identity-copy"><strong>'+esc(c.name)+'</strong><span>'+esc(c.city+', '+c.state)+'</span></span>'+symbol+'</button>';
const cards=sections.map(([title,rows])=>'<section class="card contact-section"><h2 class="section-title">'+esc(title)+'</h2>'+rows.map(([label,key])=>field(label,c[key]??'Unavailable')).join('')+'</section>').join('');
const chips=bootstrap.matches.slice(0,3).map(x=>'<button class="match" type="button" aria-pressed="'+String(x.code===m.code&&x.place[0]===m.place[0]&&x.place[1]===m.place[1]&&x.place[2]===m.place[2])+'" aria-label="'+esc(meta[x.code].name+' '+x.place[1]+' '+x.place[2]+' '+x.place[0])+'"><strong>'+esc(meta[x.code].name)+'</strong> <span>'+esc(x.place[1])+'</span></button>').join('');
export function prerender(home){return home} // no fixture contact in HTML: random contact loads first, nothing flashes
