import {generate} from './engine.ts';
import type {Locale,Place,Meta,Gender} from './types.ts';
self.onmessage=(event:MessageEvent<{code:string;place:Place;locale:Locale;meta:Meta;tz:string;seed:string;start:number;count:number;reference:string;gender:Gender}>)=>{const d=event.data;self.postMessage(Array.from({length:d.count},(_,i)=>generate(d.code,d.place,d.locale,d.meta,d.tz,d.seed,d.start+i,d.reference,d.gender)))};
