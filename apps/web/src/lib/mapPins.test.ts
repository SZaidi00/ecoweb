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
    const site = geoEqualEarth().translate([MAP_WIDTH / 2, MAP_HEIGHT / 2])([-42.5, 63.2])!
    expect(pin.head[0]).toBeCloseTo(site[0], 8)
    expect(pin.head[1]).toBeCloseTo(site[1], 8)
    expect(pin.site[0]).toBeCloseTo(site[0], 8)
    expect(pin.site[1]).toBeCloseTo(site[1], 8)
    expect(pin.offset).toBe(false)
  })

  it('gives every coincident pin a distinct, separated position', () => {
    const pins = declutterMapPins(Array.from({ length: 40 }, (_, i) => entry(`pin-${i}`, 0, 50)))
    const points = pins.map((pin) => pin.head)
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
    const points = pins.map((pin) => pin.head)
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

describe('declutterMapPins keeps pins near their sites', () => {
  const url = new URL('../../../../data/webs/index.json', import.meta.url)
  const webs = (JSON.parse(readFileSync(url, 'utf8')) as { webs: WebIndexEntry[] }).webs
  const projection = geoEqualEarth().translate([MAP_WIDTH / 2, MAP_HEIGHT / 2])
  const zooms = [1, 1.5, 2.25, 3.375, 5]
  const layouts = zooms.map((zoom) => declutterMapPins(webs, zoom))

  it('records each web\'s true site', () => {
    for (const pins of layouts) {
      for (const pin of pins) {
        const site = projection([pin.lng, pin.lat])!
        expect(pin.site[0], pin.id).toBeCloseTo(site[0], 8)
        expect(pin.site[1], pin.id).toBeCloseTo(site[1], 8)
      }
    }
  })

  it('separates every current web on screen at every zoom', () => {
    zooms.forEach((zoom, z) => {
      const pins = layouts[z]
      for (let i = 0; i < pins.length; i++) {
        for (let j = i + 1; j < pins.length; j++) {
          const gap = Math.hypot(pins[i].head[0] - pins[j].head[0], pins[i].head[1] - pins[j].head[1]) * zoom
          expect(gap, `${pins[i].id} / ${pins[j].id} at zoom ${zoom}`).toBeGreaterThanOrEqual(PIN_SPACING - 1e-6)
        }
      }
    })
  })

  it('moves no pin more than three pin widths on screen', () => {
    zooms.forEach((zoom, z) => {
      for (const pin of layouts[z]) {
        const moved = Math.hypot(pin.head[0] - pin.site[0], pin.head[1] - pin.site[1]) * zoom
        expect(moved, `${pin.id} at zoom ${zoom}`).toBeLessThanOrEqual(3 * PIN_SPACING)
      }
    })
  })

  it('brings pins closer to their sites on the map as the map is zoomed in', () => {
    const furthest = layouts.map((pins) =>
      Math.max(...pins.map((pin) => Math.hypot(pin.head[0] - pin.site[0], pin.head[1] - pin.site[1]))),
    )
    for (let z = 1; z < furthest.length; z++) expect(furthest[z]).toBeLessThan(furthest[z - 1])
    expect(furthest.at(-1)!).toBeLessThan(PIN_SPACING / 5)
  })
})

describe('pinScale', () => {
  it('counter-scales pins so zoom does not change their screen size', () => {
    for (const zoom of [1, 1.5, 3, 5]) expect(6 * zoom * pinScale(zoom)).toBe(6)
  })
})
