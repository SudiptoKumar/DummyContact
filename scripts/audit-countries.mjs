import {chromium} from 'playwright';
import bundled from '@sparticuz/chromium';
import fs from 'node:fs';
import assert from 'node:assert/strict';
import server from './serve.mjs';
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH??await bundled.executablePath(),headless:true,args:[...bundled.args,'--no-sandbox']});
const page=await browser.newPage({permissions:['clipboard-read','clipboard-write']});
const results=[];
try{
 await page.goto('http://127.0.0.1:4173/');
 await page.locator('.identity').waitFor();
 await page.locator('#mode-country').click();
 const countries=await page.locator('#country option').evaluateAll(opts=>opts.map(o=>({code:o.value,name:o.textContent})));
 assert.equal(countries.length,125);
 for(const {code,name} of countries){
  try{
   await page.locator('#country').selectOption(code);
   await page.locator('#country-generate').click();
   await page.waitForFunction(name=>document.querySelector('.match[aria-pressed=true] strong')?.textContent===name,name,{timeout:5000});
   await page.locator('#copy-json').click();
   const c=JSON.parse(await page.evaluate(()=>navigator.clipboard.readText()));
   assert.equal(c.country,name);
   assert(c.city);
   assert.match(c.account.replace(/[^0-9•]/g,''),/^\d{4}•+$/);
   assert.match(c.email,/@example\.(net|org)$/);
   assert(code==='AE'?c.postalCode==='Not applicable':c.postalCode.length>0);
   results.push({code,pass:true});
  }catch(e){results.push({code,pass:false,error:String(e)})}
 }
}finally{await browser.close();server.close();fs.writeFileSync('evidence/country-browser-results.json',JSON.stringify(results,null,2));console.log(results.filter(r=>r.pass).length+'/'+results.length+' country generation checks passed');if(results.length!==125||results.some(r=>!r.pass))process.exitCode=1}
