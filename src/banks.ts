import data from './bank-formats.json' with {type:'json'};
type Format={name:string;groups:number[];separator:string;coverage:string};
export const bankFormats:Record<string,Format>=data;
export function bankFor(code:string,digits:number){
 const e=bankFormats[code];
 if(!e)return {bankName:'No local bank documented',account:'Format unavailable',accountType:'Not applicable',accountFormat:'Reference format'};
 // Never construct an unmasked suffix: emit the four-digit fixture prefix and mask glyphs directly.
 const prefix=String(Math.abs(Math.trunc(digits))%10000).padStart(4,'0');
 let offset=0;const account=e.groups.map(n=>{const v=Array.from({length:n},(_,i)=>offset+i<4?prefix[offset+i]:'•').join('');offset+=n;return v}).join(e.separator);
 return {bankName:e.name,account,accountType:code==='US'?'Checking':e.name.startsWith('No local bank')?'Not applicable':'Current account',accountFormat:e.coverage};
}
