import { geoEqualEarth } from 'd3-geo'

import type { WebIndexEntry } from '@foodweb/schema'

export const MAP_WIDTH = 1000
export const MAP_HEIGHT = 500
export const PIN_SPACING = 19

export interface DeclutteredPin extends WebIndexEntry {
  pin: [number, number]
  offset: boolean
}

export function pinScale(zoom: number): number {
  return 1 / zoom
}

export function declutterMapPins(
  webs: WebIndexEntry[],
  width = MAP_WIDTH,
  height = MAP_HEIGHT,
  spacing = PIN_SPACING,
): DeclutteredPin[] {
  const projection = geoEqualEarth().translate([width / 2, height / 2])
  const margin = spacing / 2
  const placed: { entry: WebIndexEntry; point: [number, number]; original: [number, number] }[] = []
  const ordered = [...webs].sort((a, b) => a.lat - b.lat || a.lng - b.lng || a.id.localeCompare(b.id))
  const fits = (point: [number, number]) =>
    placed.every((other) => Math.hypot(point[0] - other.point[0], point[1] - other.point[1]) >= spacing)
  const survivesRoundTrip = (point: [number, number]) => {
    const coordinates = projection.invert?.(point)
    const roundTrip = coordinates ? projection(coordinates) : null
    return Boolean(
      roundTrip && Math.hypot(point[0] - roundTrip[0], point[1] - roundTrip[1]) < 0.001,
    )
  }
  const bounded = (point: [number, number]): [number, number] => [
    Math.max(margin, Math.min(width - margin, point[0])),
    Math.max(margin, Math.min(height - margin, point[1])),
  ]

  for (const entry of ordered) {
    const projected = projection([entry.lng, entry.lat])
    if (!projected) throw new Error(`Cannot project map pin ${entry.id}`)
    const original = bounded(projected)
    let point = original
    if (!fits(point)) {
      let found = false
      const maxRadius = Math.hypot(width, height)
      for (let radius = spacing; radius <= maxRadius && !found; radius += spacing) {
        const samples = Math.max(12, Math.ceil((2 * Math.PI * radius) / spacing))
        for (let i = 0; i < samples; i++) {
          const angle = (2 * Math.PI * i) / samples - Math.PI / 2
          const candidate = bounded([
            original[0] + radius * Math.cos(angle),
            original[1] + radius * Math.sin(angle),
          ])
          if (survivesRoundTrip(candidate) && fits(candidate)) {
            point = candidate
            found = true
            break
          }
        }
      }
      if (!found) throw new Error(`Cannot separate map pin ${entry.id}`)
    }
    placed.push({ entry, point, original })
  }

  return placed
    .map(({ entry, point, original }) => {
      const coordinates = projection.invert?.(point)
      if (!coordinates) throw new Error(`Cannot invert map pin ${entry.id}`)
      return {
        ...entry,
        pin: coordinates,
        offset: Math.hypot(point[0] - original[0], point[1] - original[1]) > 0.01,
      }
    })
    .sort((a, b) => a.name.localeCompare(b.name))
}
