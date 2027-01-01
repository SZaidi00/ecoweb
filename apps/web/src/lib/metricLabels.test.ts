import { describe, expect, it } from 'vitest'

import { biomassLabel, DEFAULT_BIOMASS_UNIT } from './metricLabels'

describe('biomassLabel', () => {
  it('uses the documented default when no unit is stored', () => {
    expect(biomassLabel()).toBe(`Biomass (${DEFAULT_BIOMASS_UNIT})`)
  })

  it('uses the source unit instead of assuming wet tonnes per square kilometre', () => {
    expect(biomassLabel('mg C/m²')).toBe('Biomass (mg C/m²)')
    expect(biomassLabel('thousand tonnes')).toBe('Biomass (thousand tonnes)')
  })
})
