/* eslint-disable @typescript-eslint/no-explicit-any -- review script reading untyped JSON */
// Review check for F001: after every single removal in every web, compare the final
// food loss the app reports (finalStates[id].dietLostPct) with a separate calculation.
// Run from the repo root: npx vite-node audits/fix-review/scripts/cascade_final_loss.mts
import { readFileSync, readdirSync, statSync } from 'node:fs'
import { simulateRemoval } from '../../../packages/cascade/src/cascade.ts'
const root = 'data/webs'
const files: string[] = []
for (const b of readdirSync(root))
  if (statSync(`${root}/${b}`).isDirectory())
    for (const f of readdirSync(`${root}/${b}`)) files.push(`${root}/${b}/${f}`)
const r6 = (x: number) => Math.round(x * 1e6) / 1e6
let runs = 0, checked = 0, wrong = 0, waveLineLower = 0
const examples: string[] = []
for (const f of files) {
  const w = JSON.parse(readFileSync(f, 'utf8'))
  const inc: Record<string, [string, number | null][]> = {}
  for (const n of w.nodes) inc[n.id] = []
  for (const e of w.edges) inc[e.predator].push([e.prey, e.weight ?? null])
  const share: Record<string, [string, number][]> = {}
  for (const n of w.nodes) {
    const L = inc[n.id]
    const s = L.reduce((a, x) => a + (x[1] ?? 0), 0)
    const q = L.filter((x) => x[1] === null).length
    const rem = q ? Math.max(0, 1 - s) : 0
    const t = s + rem
    share[n.id] = L.map(([p, v]) => [p, t > 0 ? (v === null ? rem / q : v) / t : 0])
  }
  for (const n of w.nodes) {
    runs++
    const gone = new Set([n.id])
    let ch = true
    while (ch) {
      ch = false
      for (const m of w.nodes)
        if (!gone.has(m.id)) {
          const l = share[m.id].reduce((a, [p, v]) => a + (gone.has(p) ? v : 0), 0)
          if (r6(l) > 0.7) { gone.add(m.id); ch = true }
        }
    }
    const res = simulateRemoval(w, n.id)
    for (const m of w.nodes) {
      if (m.id === n.id) continue
      const l = r6(share[m.id].reduce((a, [p, v]) => a + (gone.has(p) ? v : 0), 0))
      const fs: any = res.finalStates[m.id]
      if (!fs || !fs.loss) continue
      checked++
      if (Math.abs((fs.dietLostPct ?? -1) - l) > 0.0005) {
        wrong++
        if (examples.length < 10) examples.push(`${w.meta.id} remove ${n.id}: ${m.id} app ${fs.dietLostPct} mine ${l}`)
      }
      const lines = res.waves.flatMap((wv: any) => wv.effects.filter((e: any) => e.nodeId === m.id && e.state !== 'released'))
      const lastLine = lines[lines.length - 1]
      if (lastLine && l - lastLine.dietLostPct > 0.01) waveLineLower++
    }
  }
}
console.log({ webs: files.length, runs, nodesWithLoss: checked, finalLossWrong: wrong, waveLinesStillLowerThanFinal: waveLineLower })
console.log(examples.join('\n'))
const bam = files.find((f) => f.endsWith('/bamboung.json'))
if (bam) {
  const w = JSON.parse(readFileSync(bam, 'utf8'))
  const res = simulateRemoval(w, 'phytoplankton')
  for (const id of ['ethmalose', 'shrimps']) console.log('bamboung -phytoplankton', id, res.finalStates[id])
  console.log(res.summary.filter((s: any) => s.nodeId === 'ethmalose' || s.nodeId === 'shrimps').map((s: any) => s.text))
}
