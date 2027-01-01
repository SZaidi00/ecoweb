export const DEFAULT_BIOMASS_UNIT = 't/km² wet weight'

export function biomassLabel(unit?: string): string {
  return `Biomass (${unit ?? DEFAULT_BIOMASS_UNIT})`
}
