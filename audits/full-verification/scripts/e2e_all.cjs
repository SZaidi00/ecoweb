// Drive the real app (vite dev server) for every web: page text, badge, legend, labels, focus on every node, chips,
// chain view, removal of every node compared with an independent calculation. usage: node e2e_all.cjs OUT.jsonl SHARD N [ids...]
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const [,,OUT,SH,N,...ids]=process.argv;const B='http://127.0.0.1:5199/';const R='data/webs';
let webs=[];for(const b of fs.readdirSync(R))if(fs.statSync(R+'/'+b).isDirectory())for(const f of fs.readdirSync(R+'/'+b))webs.push(JSON.parse(fs.readFileSync(`${R}/${b}/${f}`)));
webs.sort((a,b)=>a.meta.id<b.meta.id?-1:1);if(ids.length)webs=webs.filter(w=>ids.includes(w.meta.id));else webs=webs.filter((_,i)=>i%N==SH);
const r6=x=>Math.round(x*1e6)/1e6;
function cascade(w,id){const share={};for(const n of w.nodes){const L=w.edges.filter(e=>e.predator===n.id);const s=L.reduce((a,e)=>a+(e.weight??0),0),q=L.filter(e=>e.qualitative).length,rem=q?Math.max(0,1-s):0,t=s+rem;share[n.id]=L.map(e=>[e.prey,t>0?(e.qualitative?rem/q:e.weight)/t:0])}
 const gone=new Set([id]);const lost=m=>r6(share[m].reduce((a,[p,v])=>a+(gone.has(p)?v:0),0));for(;;){const add=w.nodes.filter(n=>!gone.has(n.id)&&lost(n.id)>.7);if(!add.length)break;add.forEach(n=>gone.add(n.id))}
 const st={};for(const n of w.nodes)if(n.id!==id){const l=lost(n.id);if(l>0)st[n.id]=l>.7?'collapsed':l>=.3?'severe':'stressed'}
 const rel=new Set();for(const e of w.edges)if(gone.has(e.predator)&&e.prey!==id)rel.add(e.prey);return {st,rel}}
(async()=>{const br=await chromium.launch();const c=await br.newContext({viewport:{width:1440,height:900}});const p=await c.newPage();let errs=[];
p.on('console',m=>m.type()==='error'&&errs.push(m.text().slice(0,200)));p.on('pageerror',e=>errs.push('PAGEERROR '+e.message.slice(0,200)));
await p.goto(B+'#/about');await p.waitForSelector('main h2');
await p.evaluate(async()=>{const m=await import('/src/graph/GraphView.ts');const o=m.GraphView.create;m.GraphView.create=async function(x){const v=await o.call(m.GraphView,x);window.__v=v;return v};window.raf=()=>new Promise(r=>setTimeout(r,0));});
for(const w of webs){errs=[];const id=w.meta.id,iss=[];const t0=Date.now();
 try{await p.evaluate(h=>{window.__v=null;location.hash='#/about';setTimeout(()=>{location.hash=h},30)},'#/web/'+id);await p.waitForFunction(i=>window.__v&&window.__v.model.web.meta.id===i&&window.__v.app,id,{timeout:20000});await p.waitForTimeout(120);
 const res=await p.evaluate(async w=>{const iss=[];const v=window.__v;const t=()=>new Promise(r=>setTimeout(r,0));const T=s=>s.replace(/\s+/g,' ').trim();
  v.app.ticker.stop();const aside=document.querySelector('aside');const txt=T(aside.innerText);const need=(s,l)=>{if(!txt.includes(T(s)))iss.push('panel lacks '+l)};
  need(w.meta.name,'name');need(w.meta.location,'location');need(w.meta.tagline+'.','tagline');if(!txt.toLowerCase().includes(w.meta.provenance==='empirical'?'empirical study':'curated composite'))iss.push('badge');for(const c of w.meta.citations)need(c,'citation '+c.slice(0,40));
  if(aside.scrollWidth>aside.clientWidth+1)iss.push('panel overflows sideways by '+(aside.scrollWidth-aside.clientWidth)+'px');
  const lg=document.querySelector('[aria-label=Legend]').innerText;const q=w.edges.some(e=>e.qualitative),we=w.edges.some(e=>'weight' in e);if(lg.includes('unquantified')!==q)iss.push('legend dashed');if(lg.includes('Line width')!==we)iss.push('legend width');
  if(v.nodeViews.length!==w.nodes.length)iss.push('node count');if(v.edgeViews.length!==w.edges.length)iss.push('edge count');
  const qd=v.edgeViews.filter(e=>e.edge.qualitative).length;if(qd!==w.edges.filter(e=>e.qualitative).length)iss.push('dashed count');
  // labels
  const bx=v.nodeViews.map(n=>{const b=n.label.getBounds();return{n:n.layout.node.displayName,x:b.x+2,y:b.y+2,w:b.width-4,h:b.height-4,cx:v.screenPositionOfNode(n.layout.id)}});const s=v.viewScale;
  const host=document.querySelector('[data-testid=graph-canvas]').getBoundingClientRect();const ov=[],on=[];
  for(let i=0;i<bx.length;i++){const a=bx[i];if(a.x<0||a.y<0||a.x+a.w>host.width||a.y+a.h>host.height)iss.push('label off canvas: '+a.n);
   for(let j=0;j<bx.length;j++){const b=bx[j];if(j>i){const ox=Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x),oy=Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y);if(ox>1&&oy>1)ov.push([a.n,b.n,Math.round(ox),Math.round(oy)])}
    if(i!==j){const dx=Math.max(a.x-b.cx.x,0,b.cx.x-a.x-a.w),dy=Math.max(a.y-b.cx.y,0,b.cx.y-a.y-a.h);if(Math.hypot(dx,dy)<9*s)on.push([a.n,b.n])}}}
  if(ov.length)iss.push('labels overlap: '+JSON.stringify(ov));if(on.length)iss.push('label on another node: '+JSON.stringify(on));
  for(let i=0;i<v.nodeViews.length;i++)for(let j=i+1;j<v.nodeViews.length;j++){const a=v.nodeViews[i].layout,b=v.nodeViews[j].layout;if(Math.hypot(a.x-b.x,a.y-b.y)<22)iss.push('nodes overlap '+a.id+' '+b.id)}
  const btn=()=>[...document.querySelectorAll('ul[aria-label="Species list"] button')];
  const name=Object.fromEntries(w.nodes.map(n=>[n.id,n.displayName]));const order=v.nodeViews.map(x=>x.layout.id);
  return{iss,font:+(11*s).toFixed(1)}},w);
 iss.push(...res.iss);
 const f=await p.evaluate(async({w,exp})=>{const iss=[];const v=window.__v;const wait=async(fn,ms=3000)=>{const t=Date.now();while(!fn()){if(Date.now()-t>ms)return false;await new Promise(r=>setTimeout(r,4))}return true};const T=s=>s.replace(/\s+/g,' ').trim();
  const nm=Object.fromEntries(w.nodes.map(n=>[n.id,n.displayName]));const list=()=>[...document.querySelectorAll('ul[aria-label="Species list"] button')];
  const aside=document.querySelector('aside');const btnFor=(id)=>{const same=w.nodes.filter(n=>n.displayName===nm[id]);const L=list().filter(b=>T(b.textContent)===T(nm[id]));return L[same.findIndex(n=>n.id===id)]||L[0]};
  if(list().length!==w.nodes.length)iss.push('keyboard list count');
  for(const n of w.nodes){btnFor(n.id).click();if(!await wait(()=>v.model.getFocusedId()===n.id&&aside.querySelector('h2')?.textContent===n.displayName)){iss.push('focus failed '+n.id);continue}
   const rows=[...aside.querySelectorAll('h3')].find(h=>h.textContent==='Dependencies').parentElement.querySelectorAll('div');const got=i=>[...rows[i].querySelectorAll('button')].map(b=>b.textContent).sort().join('|');
   const prey=w.edges.filter(e=>e.predator===n.id),pred=w.edges.filter(e=>e.prey===n.id);if(got(0)!==prey.map(e=>nm[e.prey]).sort().join('|'))iss.push('eats list '+n.id);if(got(1)!==pred.map(e=>nm[e.predator]).sort().join('|'))iss.push('eaten-by list '+n.id);
   const lit=v.edgeViews.filter(e=>e.emphasis==='lit').length;if(lit!==prey.length+pred.length)iss.push('lit links '+n.id);
   const nb=new Set([...prey.map(e=>e.prey),...pred.map(e=>e.predator)]);const deg=i=>w.edges.filter(e=>e.prey===i||e.predator===i).length;const chips=v.chipLayer.children.map(c=>c.children[1].text).sort().join();const ex=[...nb].map(deg).filter(d=>d>1).map(String).sort().join();if(chips!==ex)iss.push('chips '+n.id);
   if(v.nodeViews.some(x=>x.dimmed===(x.layout.id===n.id||nb.has(x.layout.id))))iss.push('dimming '+n.id);
   const cb=[...aside.querySelectorAll('button')].find(b=>/Trace to producers/.test(b.textContent));if(cb)cb.click();await new Promise(r=>setTimeout(r,2));if(!await wait(()=>[...document.querySelectorAll('h3')].some(h=>h.textContent==='Trace to producers')))iss.push('chain did not open '+n.id);else{const ov=[...document.querySelectorAll('h3')].find(h=>h.textContent==='Trace to producers').closest('.absolute');const rowsC=[...ov.querySelectorAll('ol li')];
     const basal=new Set(w.nodes.filter(m=>!w.edges.some(e=>e.predator===m.id)).map(m=>m.displayName));if(prey.length&&!rowsC.length)iss.push('chain empty '+n.id);let bad=0;for(const r of rowsC){const B=[...r.querySelectorAll('button')];const last=B[B.length-1]?.textContent.trim();if(prey.length&&last&&!basal.has(last))bad++;const s=[...r.querySelectorAll('button')].map(b=>b.textContent.trim());const id0=B[0]&&w.nodes.filter(m=>m.displayName===s[0]).map(m=>m.id);if(prey.length&&B.length>1&&r.children[0].querySelector('button')&&!prey.some(e=>id0.includes(e.prey)))iss.push('chain first step wrong '+n.id)}if(bad)iss.push(`chain rows not ending at a base node: ${n.id} ${bad}/${rowsC.length}`);
     const uni=new Set([...ov.querySelectorAll('ol button')].map(b=>b.textContent.trim()));if(uni.size>10)iss.push('chain >10 nodes '+n.id)}
  }
  window.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape'}));if(!await wait(()=>v.model.getFocusedId()===null))iss.push('escape did not clear focus');
  // cascades
  for(const n of w.nodes){await wait(()=>[...aside.querySelectorAll('button')].some(b=>/^(Simulate a removal|Remove another species)$/.test(b.textContent.trim())));const sim=[...aside.querySelectorAll('button')].find(b=>/^(Simulate a removal|Remove another species)$/.test(b.textContent.trim()));if(!sim){iss.push('no simulate button at '+n.id);break}
   sim.click();if(!await wait(()=>/CASCADE MODE/.test(document.body.innerText))){iss.push('arming failed '+n.id);break}
   btnFor(n.id).click();if(!await wait(()=>v.cascadeTimeline)){iss.push('cascade did not start '+n.id);break}
   let k=0;while(v.cascadeTimeline&&k++<60)v.tickCascade(400);if(!await wait(()=>[...aside.querySelectorAll('button')].some(b=>/Remove another/.test(b.textContent)))){iss.push('cascade did not finish '+n.id);break}
   const E=exp[n.id];const bad=v.nodeViews.filter(x=>x.layout.id!==n.id&&((x.cascadeLoss??null)!==(E.st[x.layout.id]??null)||((E.st[x.layout.id]??null)!=='collapsed'&&x.cascadeReleased!==E.rel.includes(x.layout.id)))).map(x=>x.layout.id+' app:'+x.cascadeLoss+(x.cascadeReleased?'+rel':'')+' calc:'+(E.st[x.layout.id]??null)+(E.rel.includes(x.layout.id)?'+rel':''));if(bad.length)iss.push('cascade differs '+n.id+': '+bad.join());
   if(!T(aside.innerText).includes(T(n.displayName)))iss.push('cascade panel lacks name '+n.id)}
  return iss},{w,exp:Object.fromEntries(w.nodes.map(n=>{const x=cascade(w,n.id);return[n.id,{st:x.st,rel:[...x.rel]}]}))});
 iss.push(...f);fs.appendFileSync(OUT,JSON.stringify({id,font:res.font,iss,errs:errs.slice(0,5),ms:Date.now()-t0})+'\n')}
 catch(e){fs.appendFileSync(OUT,JSON.stringify({id,iss,crash:e.message.slice(0,300),errs})+'\n')}
 }
await br.close()})()
