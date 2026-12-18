import fs from 'node:fs';import * as faker from '@faker-js/faker';
const manifest=JSON.parse(fs.readFileSync('public/data/manifest.json'));
const explicit={US:'EN_US',GB:'EN_GB',CA:'EN_CA',AU:'EN_AU',DE:'DE',FR:'FR',NL:'NL',CH:'DE_CH',SE:'SV',NO:'NB_NO',DK:'DA',IE:'EN_IE',NZ:'EN_AU',SG:'EN',JP:'JA',BE:'NL_BE',AT:'DE_AT',ES:'ES',IT:'IT',PT:'PT_PT',FI:'FI',PL:'PL',CZ:'CS_CZ',KR:'KO',AE:'AR',SA:'AR',QA:'AR',KW:'AR',IL:'HE',ZA:'EN_ZA',MX:'ES_MX',BR:'PT_BR',IN:'EN_IN',AD:'ES',AL:'EN',AM:'HY',AR:'ES',AX:'SV',AZ:'AZ',BD:'BN_BD',BG:'EN',BY:'RU',CL:'ES',CN:'ZH_CN',CO:'ES',CR:'ES',CY:'EL',DO:'ES',DZ:'AR',EC:'ES',EE:'EN',FK:'EN_GB',FO:'DA',GF:'FR',GG:'EN_GB',GI:'EN_GB',GL:'DA',GP:'FR',GT:'ES',HK:'EN_HK',HN:'ES',HR:'HR',HT:'FR',HU:'HU',ID:'ID_ID',IM:'EN_GB',IS:'EN',JE:'EN_GB',KE:'EN',LI:'DE_CH',LK:'EN_IN',LT:'EN',LU:'FR_LU',LV:'LV',MA:'AR',MC:'FR',MD:'RO_MD',MK:'MK',MN:'EN',MO:'ZH_CN',MQ:'FR',MT:'EN',MW:'EN',MY:'EN',NC:'FR',NF:'EN_AU',PA:'ES',PE:'ES',PF:'FR',PH:'EN',PK:'UR',PM:'FR',PR:'ES',PY:'ES',RE:'FR',RO:'RO',RS:'SR_RS_latin',RU:'RU',SI:'HR',SJ:'NB_NO',SK:'SK',SM:'IT',TH:'TH',TR:'TR',UA:'UK',UY:'ES',VA:'IT',VN:'VI',WF:'FR',YT:'FR'};
const countrySpecific=new Set('US GB CA AU DE FR NL CH SE NO DK IE JP BE AT ES IT PT FI PL CZ KR IL ZA MX BR IN AM AZ BD CN HR HU ID LV LU MD MK RO RS RU SK TH TR UA VN HK'.split(' '));
const clean=v=>v.trim().replace(/[\r\n]/g,' ');
for(const c of [...Object.keys(manifest.countries),'AE']){
 const k=explicit[c]??'EN';const f=faker['faker'+k]??faker.fakerEN;f.seed(42000+c.charCodeAt(0)*100+c.charCodeAt(1));
 const collect=(fn)=>{const set=new Set();for(let i=0;i<120;i++){try{const v=clean(fn());if(v)set.add(v)}catch{}}return [...set]};
 const man=collect(()=>f.person.firstName('male')),woman=collect(()=>f.person.firstName('female')),last=collect(()=>f.person.lastName());
 const prior=fs.existsSync('public/locales/'+c+'.json')?JSON.parse(fs.readFileSync('public/locales/'+c+'.json')):null;
 // Faker street labels may be generated; deliberately retain visibly synthetic street names from the approved packs.
 const street=prior?.street??['Sample Street','Demo Road','Test Lane'];
 const layout=prior?.layout??(['CN','KR','JP','VN'].includes(c)?'japan':['US','GB','CA','AU','NZ','IE','SG'].includes(c)?'western':'europe');
 fs.writeFileSync('public/locales/'+c+'.json',JSON.stringify({man,woman,last,street,layout,nameCoverage:countrySpecific.has(c)?'Country locale':explicit[c]?'Related-language locale':'Generic locale'}));
}
fs.rmSync('public/locales/DEFAULT.json',{force:true});
