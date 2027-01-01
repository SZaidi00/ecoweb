/* eslint-disable @typescript-eslint/no-require-imports -- plain CommonJS script run directly with node */
/* global document, getComputedStyle */
// Biome grid cards, biome pages and the map biome filter compared with the web files themselves. usage: node e2e_biomes.cjs
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const B='http://127.0.0.1:5199/';
const W=[];for(const d of fs.readdirSync('data/webs'))if(fs.statSync('data/webs/'+d).isDirectory())for(const f of fs.readdirSync('data/webs/'+d)){const w=JSON.parse(fs.readFileSync(path.join('data/webs',d,f)));W.push({...w.meta,dir:d,n:w.nodes.length})}
const by={};for(const w of W)(by[w.dir]??=[]).push(w);const norm=s=>s.replace(/\s+/g,' ').trim();
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1440,height:1300}});const er=[];p.on('pageerror',e=>er.push(e.message));p.on('console',m=>m.type()==='error'&&er.push(m.text()));
const badge=w=>w.provenance==='empirical'?'Empirical study':'Curated composite';
const cmp=(label,list,cards)=>{let bad=0;const m=new Map(cards.map(c=>[c.href,c.t]));if(m.size!==list.length||cards.length!==list.length){bad++;console.log(label,'count',cards.length,'expected',list.length)}for(const w of list){const t=m.get('#/web/'+w.id);for(const [k,v] of [['name',w.name],['loc',w.location],['tag',w.tagline],['n',w.n+' functional groups'],['badge',badge(w)]])if(!t||!t.toLowerCase().includes(norm(v).toLowerCase())){bad++;console.log(label,w.id,'no',k,(t||'').slice(0,150))}}console.log(label,'cards',cards.length,'faults',bad)};
const grab=()=>p.evaluate(()=>[...document.querySelectorAll('main a[href*="#/web/"], section a[href*="#/web/"]')].map(a=>({href:a.getAttribute('href'),t:a.textContent.replace(/\s+/g,' ')})));
for(const d in by){await p.goto(B+'#/biome/'+d);await p.waitForSelector('section h1');await p.waitForTimeout(250);cmp('page '+d,by[d],await grab())}
await p.goto(B+'#/');await p.waitForSelector('svg.rsm-atlas g[role=button]');
const pills=p.locator('[aria-label="Filter map by biome"] button');const n=await pills.count();
const state=()=>p.evaluate(()=>[...document.querySelectorAll('svg.rsm-atlas g[role=button]')].map(g=>[g.getAttribute('aria-label'),g.outerHTML.slice(0,260),getComputedStyle(g).opacity,getComputedStyle(g).pointerEvents,g.tabIndex]));
const s0=await state();console.log('pins',s0.length,'pills',n);console.log('sample attrs',s0[0][1]);
for(let i=0;i<n;i++){const t=await pills.nth(i).textContent();await pills.nth(i).click();await p.waitForTimeout(500);const s=await state();const vals={};for(const x of s){const k=x[2]+'/'+x[3]+'/tab'+x[4];vals[k]=(vals[k]||0)+1}console.log(t,JSON.stringify(vals));await pills.nth(i).click()}
await p.waitForTimeout(400);const tabs=await p.locator('button',{hasText:/browse|list|grid/i}).allTextContents();console.log('view buttons',tabs);
const btn=p.locator('button',{hasText:/browse|list|grid/i}).first();if(await btn.count()){await btn.click();await p.waitForTimeout(700)}cmp('grid all',W,await grab());console.log('errors',er.length,er.slice(0,3));await b.close()})()
