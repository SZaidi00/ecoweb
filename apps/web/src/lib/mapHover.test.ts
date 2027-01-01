import { describe, expect, it } from 'vitest'

import type { DeclutteredPin } from './mapPins'
import { hoverCardLayout, wrapCardText } from './mapHover'

function pin(overrides: Partial<DeclutteredPin> = {}): DeclutteredPin {
  return {
    id: 'test',
    name: 'Test',
    biome: 'marine',
    location: 'Test location',
    nodeCount: 1,
    provenance: 'composite',
    tagline: 'Test',
    lat: 0,
    lng: 0,
    head: [0, 0],
    site: [0, 0],
    offset: false,
    ...overrides,
  }
}

describe('map hover cards', () => {
  it('wraps long names and locations without discarding text', () => {
    const name = 'Azerbaijan Forest–Steppe Mosaic'
    const location = 'Baía da Onça, a deliberately long place name, Pará, Brazil'
    const layout = hoverCardLayout(pin({ name, location }))
    expect(layout.nameLines.join(' ')).toBe(name)
    expect(layout.locationLines.join(' ')).toBe(location)
    expect(layout.nameLines.every((line) => line.length <= 27)).toBe(true)
    expect(layout.locationLines.every((line) => line.length <= 36)).toBe(true)
    expect(layout.height).toBeGreaterThan(74)
  })

  it('splits words that cannot fit on one line', () => {
    expect(wrapCardText('Supercalifragilisticexpialidocious', 10).join('')).toBe(
      'Supercalifragilisticexpialidocious',
    )
  })

  it('moves cards inward at both map edges and below high-latitude pins', () => {
    expect(hoverCardLayout(pin({ lng: 179 })).x).toBe(-210)
    expect(hoverCardLayout(pin({ lng: -179 })).x).toBe(10)
    expect(hoverCardLayout(pin({ lat: 70 })).top).toBe(14)
  })
})
