/* eslint-disable @typescript-eslint/no-require-imports -- plain CommonJS script run directly with node */
// Look at the main views once. usage: node e2e_look.cjs OUTDIR [BASE]
const {chromium}=require('playwright');const O=process.argv[2],B=process.argv[3]||'http://127.0.0.1:4173/';
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1440,height:900}});const p=await c.newPage();
p.on('console',m=>['error','warning'].includes(m.type())&&console.log('console',m.type(),m.text().slice(0,200)));p.on('pageerror',e=>console.log('pageerror',e.message));p.on('requestfailed',r=>console.log('reqfail',r.url().slice(0,100)));
await p.goto(B);await p.waitForSelector('svg.rsm-atlas');await p.waitForTimeout(800);await p.screenshot({path:O+'/map.png',fullPage:true});
await p.goto(B+'#/web/icelandic-waters-ecopath');await p.waitForSelector('canvas');await p.waitForTimeout(1500);await p.screenshot({path:O+'/web.png'});
await p.goto(B+'#/web/icelandic-waters-ecopath?focus=herring');await p.waitForTimeout(1500);await p.locator('summary').first().click();await p.waitForTimeout(300);await p.locator('dl').scrollIntoViewIfNeeded();await p.screenshot({path:O+'/focus.png'});
await b.close()})()
