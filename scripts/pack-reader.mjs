import fs from 'node:fs';import {gunzipSync} from 'node:zlib';
export const readPack=path=>JSON.parse(gunzipSync(fs.readFileSync(path)));
export const countryGroup=(info,pre)=>info.count<=5000?'all':pre.slice(0,2);
export const countryRows=(m,code,pre)=>readPack('public/data/countries/'+code+'/'+countryGroup(m.countries[code],pre)+'.pack')[pre];
export const reverseRows=pre=>readPack('public/data/reverse/'+pre.slice(0,2)+'.pack')[pre];
