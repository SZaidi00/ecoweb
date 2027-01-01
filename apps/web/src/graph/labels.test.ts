import { describe, expect, it } from 'vitest'

import { labelsOverlap, labelScaleForViewport } from './labels'

describe('labelScaleForViewport', () => {
  it('keeps labels at the 11px minimum when the whole web is fitted', () => {
    expect(11 * 0.647 * labelScaleForViewport(0.647)).toBeCloseTo(11)
    expect(labelScaleForViewport(1)).toBe(1)
  })

  it('does not shrink labels when zooming in', () => {
    expect(labelScaleForViewport(2)).toBe(1)
  })
})

describe('labelsOverlap', () => {
  it('detects intersections but not adjacent labels', () => {
    const a = { x: 0, y: 0, width: 20, height: 10 }
    expect(labelsOverlap(a, { x: 19, y: 0, width: 20, height: 10 }, 0)).toBe(true)
    expect(labelsOverlap(a, { x: 20, y: 0, width: 20, height: 10 })).toBe(false)
    expect(labelsOverlap(a, { x: 0, y: 10, width: 20, height: 10 })).toBe(false)
  })
})
