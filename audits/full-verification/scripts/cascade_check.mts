/* eslint-disable @typescript-eslint/no-explicit-any -- one-off audit script reading untyped JSON */
// Independent cascade implementation vs packages/cascade, every node of every web.
import { readFileSync, readdirSync, statSync } from 'node:fs'
import { simulateRemoval } from '../../../packages/cascade/src/cascade.ts'
const root='data/webs'; const files:string[]=[]
for (const b of readdirSync(root)) if (statSync(`${root}/${b}`).isDirectory()) for (const f of readdirSync(`${root}/${b}`)) files.push(`${root}/${b}/${f}`)
let runs=0,mismatch=0,stale=0,capped=0; const ex:string[]=[]; let maxw=0; let detRel=0; const lowDoc:string[]=[]
const r6=(x:number)=>Math.round(x*1e6)/1e6
for (const f of files){ const w=JSON.parse(readFileSync(f,'utf8'))
 const inc:any={}; for(const n of w.nodes) inc[n.id]=[]
 for(const e of w.edges) inc[e.predator].push([e.prey,e.weight??null])
 const share:any={}
 for(const n of w.nodes){const L=inc[n.id];const s=L.reduce((a:number,x:any)=>a+(x[1]??0),0);const q=L.filter((x:any)=>x[1]===null).length;const rem=q?Math.max(0,1-s):0;const t=s+rem
  share[n.id]=L.map(([p,v]:any)=>[p,t>0?(v===null?rem/q:v)/t:0]); if(L.length&&!q&&s<0.5) lowDoc.push(`${w.meta.id}/${n.id} ${s.toFixed(3)}`)}
 for(const n of w.nodes){ runs++
  const gone=new Set([n.id]); let ch=true
  while(ch){ch=false; const add:string[]=[]; for(const m of w.nodes) if(!gone.has(m.id)){const l=share[m.id].reduce((a:number,[p,v]:any)=>a+(gone.has(p)?v:0),0); if(r6(l)>0.7) add.push(m.id)} for(const a of add){gone.add(a);ch=true}}
  const res=simulateRemoval(w,n.id); maxw=Math.max(maxw,res.waves.length); if(res.waves.length>=10)capped++
  const last:any={}; for(const wv of res.waves) for(const e of wv.effects) if(e.state!=='released') last[e.nodeId]=e
  for(const m of w.nodes){ if(m.id===n.id) continue
   const l=r6(share[m.id].reduce((a:number,[p,v]:any)=>a+(gone.has(p)?v:0),0)); const st=l>0.7?'collapsed':l>=0.3?'severe':l>0?'stressed':null
   const got=res.finalStates[m.id]?.loss??null
   if((gone.has(m.id)?'collapsed':st)!==got){mismatch++; if(ex.length<5) ex.push(`MIS ${w.meta.id} -${n.id} ${m.id} mine=${st} app=${got}`)}
   const rel=w.edges.some((e:any)=>e.prey===m.id&&gone.has(e.predator)); if(rel!==(res.finalStates[m.id]?.released??false)&&!gone.has(m.id)){mismatch++; ex.push(`REL ${w.meta.id} ${n.id} ${m.id}`)}
   if(rel&&m.functionalRole==='detritus')detRel++
   if(!gone.has(m.id)&&l>0&&last[m.id]&&l-last[m.id].dietLostPct>0.01){stale++; if(stale<=12) ex.push(`STALE ${w.meta.id}: remove ${n.id}: ${m.id} shown ${(last[m.id].dietLostPct*100).toFixed(1)}% final ${(l*100).toFixed(1)}% (${got})`)}
  }}}
console.log({webs:files.length,runs,mismatch,stale,capped,maxw,detRel,lowDoc:lowDoc.length}); console.log(ex.join('\n')); console.log(lowDoc.join('; '))
