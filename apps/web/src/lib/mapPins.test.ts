import { readFileSync } from 'node:fs'

import { geoEqualEarth } from 'd3-geo'
import { describe, expect, it } from 'vitest'

import type { WebIndexEntry } from '@foodweb/schema'

import { declutterMapPins, MAP_HEIGHT, MAP_WIDTH, PIN_SPACING, pinScale } from './mapPins'

function entry(id: string, lng: number, lat: number): WebIndexEntry {
  return {
    id,
    name: id,
    biome: 'marine',
    location: 'Test',
    nodeCount: 1,
    provenance: 'composite',
    tagline: 'Test',
    lat,
    lng,
  }
}

describe('declutterMapPins', () => {
  it('leaves an isolated pin at its source coordinates', () => {
    const [pin] = declutterMapPins([entry('isolated', -42.5, 63.2)])
    expect(pin.pin[0]).toBeCloseTo(-42.5, 8)
    expect(pin.pin[1]).toBeCloseTo(63.2, 8)
    expect(pin.offset).toBe(false)
  })

  it('gives every coincident pin a distinct, separated position', () => {
    const pins = declutterMapPins(Array.from({ length: 40 }, (_, i) => entry(`pin-${i}`, 0, 50)))
    const projection = geoEqualEarth().translate([MAP_WIDTH / 2, MAP_HEIGHT / 2])
    const points = pins.map((pin) => projection(pin.pin)!)
    for (let i = 0; i < points.length; i++) {
      for (let j = i + 1; j < points.length; j++) {
        expect(
          Math.hypot(points[i][0] - points[j][0], points[i][1] - points[j][1]),
          `${pins[i].id} / ${pins[j].id}`,
        ).toBeGreaterThanOrEqual(PIN_SPACING - 1e-7)
      }
    }
  })

  it('separates every current web at the default map scale', () => {
    const url = new URL('../../../../data/webs/index.json', import.meta.url)
    const webs = (JSON.parse(readFileSync(url, 'utf8')) as { webs: WebIndexEntry[] }).webs
    const pins = declutterMapPins(webs)
    const projection = geoEqualEarth().translate([MAP_WIDTH / 2, MAP_HEIGHT / 2])
    const points = pins.map((pin) => projection(pin.pin)!)
    expect(pins).toHaveLength(webs.length)
    for (let i = 0; i < points.length; i++) {
      for (let j = i + 1; j < points.length; j++) {
        expect(
          Math.hypot(points[i][0] - points[j][0], points[i][1] - points[j][1]),
          `${pins[i].id} / ${pins[j].id}`,
        ).toBeGreaterThanOrEqual(PIN_SPACING - 1e-7)
      }
    }
  })
})

describe('pinScale', () => {
  it('counter-scales pins so zoom does not change their screen size', () => {
    for (const zoom of [1, 1.5, 3, 5]) expect(6 * zoom * pinScale(zoom)).toBe(6)
  })
})
