import { geoEqualEarth } from 'd3-geo'

import type { WebIndexEntry } from '@foodweb/schema'

export const MAP_WIDTH = 1000
export const MAP_HEIGHT = 500
/**
 * Smallest distance between two pin centres, in screen units at zoom 1. The
 * drawn pin is 6 units across its radius plus a 1.5 stroke, so 14 keeps the
 * visible discs apart while keeping every pin's centre clickable.
 */
export const PIN_SPACING = 14

export interface DeclutteredPin extends WebIndexEntry {
  /** Where the clickable pin is drawn, in map units (same space as the land). */
  head: [number, number]
  /** The study site itself, in map units. */
  site: [number, number]
  /** True when the pin had to be moved aside from its site at this zoom. */
  offset: boolean
}

export function pinScale(zoom: number): number {
  return 1 / zoom
}

const PULL_ROUNDS = 300
const SEPARATE_ROUNDS = 2000
const PULL = 0.02

/**
 * Places one pin per web. A pin stays on its study site unless it would cover
 * another pin on screen at the given zoom. Crowded pins are pushed apart only as
 * far as needed, while being pulled back towards their sites, so the move is
 * small and shrinks as the map is zoomed in. The map draws a short line from
 * each moved pin to its site.
 */
export function declutterMapPins(
  webs: WebIndexEntry[],
  zoom = 1,
  width = MAP_WIDTH,
  height = MAP_HEIGHT,
  spacing = PIN_SPACING,
): DeclutteredPin[] {
  const projection = geoEqualEarth().translate([width / 2, height / 2])
  const gap = spacing / zoom
  const margin = gap / 2
  const ordered = [...webs].sort((a, b) => a.lat - b.lat || a.lng - b.lng || a.id.localeCompare(b.id))
  const sites = ordered.map((entry) => {
    const projected = projection([entry.lng, entry.lat])
    if (!projected) throw new Error(`Cannot project map pin ${entry.id}`)
    return projected as [number, number]
  })
  const bound = (point: [number, number]) => {
    point[0] = Math.max(margin, Math.min(width - margin, point[0]))
    point[1] = Math.max(margin, Math.min(height - margin, point[1]))
  }
  const heads = sites.map(([x, y], i) => {
    const point: [number, number] = [x, y]
    // Pins that share a site start on a tiny deterministic spiral so they can separate.
    const twins = sites.slice(0, i).filter(([sx, sy]) => sx === x && sy === y).length
    if (twins > 0) {
      const angle = twins * 2.399963
      point[0] += Math.cos(angle) * 1e-3 * twins
      point[1] += Math.sin(angle) * 1e-3 * twins
    }
    bound(point)
    return point
  })

  const separate = () => {
    const cells = new Map<string, number[]>()
    const key = (x: number, y: number) => `${Math.floor(x / gap)},${Math.floor(y / gap)}`
    heads.forEach(([x, y], i) => {
      const k = key(x, y)
      const list = cells.get(k)
      if (list) list.push(i)
      else cells.set(k, [i])
    })
    let overlaps = 0
    for (let i = 0; i < heads.length; i++) {
      const cx = Math.floor(heads[i][0] / gap)
      const cy = Math.floor(heads[i][1] / gap)
      for (let dx = -1; dx <= 1; dx++) {
        for (let dy = -1; dy <= 1; dy++) {
          for (const j of cells.get(`${cx + dx},${cy + dy}`) ?? []) {
            if (j <= i) continue
            let vx = heads[j][0] - heads[i][0]
            let vy = heads[j][1] - heads[i][1]
            let distance = Math.hypot(vx, vy)
            if (distance >= gap) continue
            overlaps++
            if (distance < 1e-9) {
              const angle = (i * 7 + j * 13) % 360
              vx = Math.cos((angle * Math.PI) / 180)
              vy = Math.sin((angle * Math.PI) / 180)
              distance = 1
            }
            const push = (gap - distance) / 2 + gap * 1e-4
            const ux = vx / distance
            const uy = vy / distance
            heads[i][0] -= ux * push
            heads[i][1] -= uy * push
            heads[j][0] += ux * push
            heads[j][1] += uy * push
          }
        }
      }
    }
    heads.forEach(bound)
    return overlaps
  }

  for (let round = 0; round < PULL_ROUNDS; round++) {
    const overlaps = separate()
    if (overlaps === 0 && round > 0) break
    heads.forEach((point, i) => {
      point[0] += (sites[i][0] - point[0]) * PULL
      point[1] += (sites[i][1] - point[1]) * PULL
    })
  }
  let separated = false
  for (let round = 0; round < SEPARATE_ROUNDS && !separated; round++) separated = separate() === 0
  if (!separated) throw new Error('Cannot separate map pins')

  return ordered
    .map((entry, i) => ({
      ...entry,
      head: heads[i],
      site: sites[i],
      offset: Math.hypot(heads[i][0] - sites[i][0], heads[i][1] - sites[i][1]) > 0.01 / zoom,
    }))
    .sort((a, b) => a.name.localeCompare(b.name))
}
