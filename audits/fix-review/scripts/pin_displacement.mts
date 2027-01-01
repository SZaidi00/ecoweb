// Review check for F070: how far does the new map declutter move each pin from its study site?
// Run from the repo root: npx vite-node audits/fix-review/scripts/pin_displacement.mts
import { readFileSync } from 'node:fs'
import { declutterMapPins } from '../../../apps/web/src/lib/mapPins.ts'
const index = JSON.parse(readFileSync('data/webs/index.json', 'utf8')).webs
const pins = declutterMapPins(index)
const R = 6371
const km = (a: [number, number], b: [number, number]) => {
  const [lng1, lat1] = a.map((x) => (x * Math.PI) / 180)
  const [lng2, lat2] = b.map((x) => (x * Math.PI) / 180)
  const h = Math.sin((lat2 - lat1) / 2) ** 2 + Math.cos(lat1) * Math.cos(lat2) * Math.sin((lng2 - lng1) / 2) ** 2
  return 2 * R * Math.asin(Math.sqrt(h))
}
const rows = pins.map((p) => ({ id: p.id, moved: p.offset, km: Math.round(km([p.lng, p.lat], p.pin)), to: p.pin.map((x) => x.toFixed(2)).join(', '), from: `${p.lat}, ${p.lng}` }))
rows.sort((a, b) => b.km - a.km)
const moved = rows.filter((r) => r.moved)
console.log({ webs: rows.length, moved: moved.length, over100km: rows.filter((r) => r.km > 100).length, over500km: rows.filter((r) => r.km > 500).length, over1000km: rows.filter((r) => r.km > 1000).length })
for (const r of rows.slice(0, process.env.ALL ? rows.length : 25)) console.log(`${r.id}: ${r.km} km; site (lat, lng) ${r.from}; pin drawn at (lng, lat) ${r.to}`)
