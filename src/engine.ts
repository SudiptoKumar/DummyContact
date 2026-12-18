import {bankFor} from './banks.ts';
import type {Contact,Locale,Place,Gender} from './types.ts';
export const normalize=(v:string)=>v.toUpperCase().replace(/[^A-Z0-9]/g,'');
export const prefix=(v:string)=>normalize(v).slice(0,3);
export function rng(seed:string){let h=2166136261;for(const c of seed){h=Math.imul(h^c.charCodeAt(0),16777619)}return()=>{h+=0x6D2B79F5;let t=h;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return ((t^t>>>14)>>>0)/4294967296}}
export function generate(c:string,p:Place,l:Locale,m:{name:string;currency:string;language:string;calling:string},tz:string,seed:string,index=0,reference='2026-12-18',gender:Gender='random'):Contact{
 const r=rng(seed+'|'+c+'|'+p.join('|')+'|'+index),integer=(a:number,b:number)=>a+Math.floor(r()*(b-a+1)),pick=(a:string[])=>a[integer(0,a.length-1)];
 const sex=gender==='random'?(r()<.5?'man':'woman'):gender;const first=pick(sex==='man'?l.man:l.woman),last=pick(l.last),name=c==='JP'?last+' '+first:first+' '+last;
 const simple=(v:string)=>v.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]/g,'');
 const a=simple(first)||'sample',b=simple(last)||'contact',digits=String(integer(1000,9999));
 const provider=pick(['Gmail','Yahoo','Outlook','Hotmail','iCloud','Proton','AOL','Live']);const styles:Record<string,string>={Gmail:a+'.'+b+digits,Yahoo:a+'_'+b+digits,Outlook:a+'.'+b,Hotmail:a+b+digits,iCloud:a+'.'+b,Proton:a+'_'+b,AOL:a+b+digits,Live:a+'.'+b+digits};
 const username=styles[provider],email=username+'@'+pick(['example.net','example.org']);
 const number=integer(10,899),unit='Unit '+integer(1,99),street=l.layout==='europe'?pick(l.street)+' '+number:number+' '+pick(l.street);
 const [postal,city,state,region,lat,lon]=p;
 const country=m.name, cityLine=c==='AE'?[city,state].filter((v,i,a)=>v&&a.indexOf(v)===i).join(', '):['US','CA','AU'].includes(c)?[city,(region||state)+' '+postal].filter(Boolean).join(', '):[postal,city,state].filter(Boolean).join(' ');
 const fullAddress=l.layout==='japan'?[postal,state,city,street,unit,country].join('\n'):[street+', '+unit,cityLine,country].join('\n');
 const born=integer(1960,2000)+'-'+String(integer(1,12)).padStart(2,'0')+'-'+String(integer(1,28)).padStart(2,'0');
 const age=Number(reference.slice(0,4))-Number(born.slice(0,4))-(reference.slice(5)<born.slice(5)?1:0);
 let phoneNational='XXX XXX XXXX',phoneInternational=m.calling+' '+phoneNational,phoneType='Format only';
 if((c==='US'&&city==='Beverly Hills'&&region==='CA')||(c==='CA'&&city==='Toronto')){const area=c==='US'?'310':'416';phoneNational='('+area+') 555-01'+String(integer(0,99)).padStart(2,'0');phoneInternational='+1 '+phoneNational;phoneType='Reserved fiction range'}
 else{const masks:Record<string,string>={US:'(XXX) XXX-XXXX',CA:'(XXX) XXX-XXXX',GB:'0XX XXXX XXXX',AU:'0X XXXX XXXX',DE:'0XXX XXXXXXX',FR:'0X XX XX XX XX',NL:'0X XXXXXXXX',CH:'0XX XXX XX XX',SE:'0XX XXX XX XX',NO:'XXX XX XXX',DK:'XX XX XX XX',IE:'0XX XXX XXXX',NZ:'0X XXX XXXX',SG:'XXXX XXXX',JP:'0XX XXXX XXXX',IN:'XXXXX XXXXX'};phoneNational=masks[c]??'XXX XXX XXXX';phoneInternational=m.calling==='Unavailable'?'Unavailable':m.calling+' '+phoneNational.replace(/^0/,'')}
 return {dataType:'Synthetic test data',name,firstName:first,lastName:last,gender:sex==='man'?'Male':'Female',birthday:born,age:String(age),username,email,emailProvider:provider,phoneInternational,phoneNational,phoneType,callingCode:m.calling,street,unit,address:fullAddress,city,state:state||'Unavailable',postalCode:c==='AE'?'Not applicable':postal,country,latitude:lat===null?'Unavailable':String(lat),longitude:lon===null?'Unavailable':String(lon),timezone:tz,currency:m.currency,language:m.language,...bankFor(c,integer(1000,9999)),bankCurrency:m.currency,nameCoverage:l.nameCoverage,postalCoverage:c==='AE'?'No postal system; grid excluded':['GB','CA','NL'].includes(c)?'Full-code dataset':'Dataset coverage'};
}
export function csv(rows:Contact[]){const keys=Object.keys(rows[0]??{});const q=(s:string)=>'"'+(/^[=+\-@\t\r]/.test(s)?"'"+s:s).replace(/"/g,'""')+'"';return [keys.map(q).join(','),...rows.map(r=>keys.map(k=>q(r[k]??'')).join(','))].join('\r\n')}
export function vcard(rows:Contact[]){const esc=(s:string)=>s.replace(/\\/g,'\\\\').replace(/\r?\n/g,'\\n').replace(/;/g,'\\;').replace(/,/g,'\\,');return rows.map(r=>['BEGIN:VCARD','VERSION:3.0','FN:'+esc(r.name),'N:'+esc(r.name)+';;;;','EMAIL:'+esc(r.email),...(r.phoneType==='Reserved fiction range'?['TEL:'+esc(r.phoneInternational)]:[]),'ADR:;'+esc(r.unit)+';'+esc(r.street)+';'+esc(r.city)+';'+esc(r.state)+';'+esc(r.postalCode)+';'+esc(r.country),'BDAY:'+r.birthday,'NOTE:'+esc(txt([r])),'END:VCARD'].join('\r\n')).join('\r\n')+'\r\n'}
export const txt=(rows:Contact[])=>rows.map(r=>Object.entries(r).map(([k,v])=>k+': '+v).join('\n')).join('\n\n');
