import type {Meta} from './types.ts';
import raw from './country-meta.json';
export const meta = raw as Record<string,Meta>;
export const tierA = 'US GB CA AU DE FR NL CH SE NO DK IE NZ SG JP'.split(' ');
export const tierB = 'BE AT ES IT PT FI PL CZ KR AE SA QA KW IL ZA MX BR IN'.split(' ');
export const tier = (c:string) => tierA.includes(c)?0:tierB.includes(c)?1:2;
export const label = (c:string) => meta[c]?.name ?? c;
export const coverage = (c:string) => c==='AE'?'No verified postal codes': ['GB','CA','NL'].includes(c)?'Full-code dataset':'Dataset coverage';
