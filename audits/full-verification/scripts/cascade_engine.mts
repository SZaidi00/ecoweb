/* eslint-disable @typescript-eslint/no-explicit-any -- one-off audit script reading untyped JSON */
import { readFileSync, readdirSync, existsSync } from 'node:fs'
import { simulateRemoval } from '../../../packages/cascade/src/cascade.ts'
const out=JSON.parse(process.argv[2]).map(([w,x]:string[])=>{const b=readdirSync('data/webs').find(d=>existsSync(`data/webs/${d}/${w}.json`));const r:any=simulateRemoval(JSON.parse(readFileSync(`data/webs/${b}/${w}.json`,'utf8')),x);return Object.fromEntries(Object.entries(r.finalStates).filter(([k,v]:any)=>k!==x&&v.loss).map(([k,v]:any)=>[k,v.loss]))})
console.log(JSON.stringify(out))
