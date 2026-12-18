export type Place = [postal:string,city:string,state:string,region:string,lat:number|null,lon:number|null];
export type Country = {count:number;shards:Record<string,[number,number]>;example:Place;states:Record<string,Place>;coverage:string};
export type Manifest = {version:string;countries:Record<string,Country>;excluded:Record<string,number>};
export type Contact = Record<string,string>;
export type Gender = 'man'|'woman'|'random';
export type Locale = {man:string[];woman:string[];last:string[];street:string[];layout:string;nameCoverage:string};
export type Meta = {name:string;currency:string;language:string;calling:string};
