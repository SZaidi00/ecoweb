import type { DeclutteredPin } from './mapPins'

export function wrapCardText(text: string, maxLength: number): string[] {
  const lines: string[] = []
  let line = ''
  for (const word of text.split(/\s+/)) {
    if (word.length > maxLength) {
      if (line) lines.push(line)
      line = ''
      for (let offset = 0; offset < word.length; offset += maxLength) {
        lines.push(word.slice(offset, offset + maxLength))
      }
      continue
    }
    const candidate = line ? `${line} ${word}` : word
    if (candidate.length > maxLength && line) {
      lines.push(line)
      line = word
    } else {
      line = candidate
    }
  }
  if (line) lines.push(line)
  return lines.length ? lines : ['']
}

export function hoverCardLayout(pin: DeclutteredPin) {
  const nameLines = wrapCardText(pin.name, 27)
  const locationLines = wrapCardText(pin.location, 36)
  const note = pin.offset ? 11 : 0
  const nameHeight = (nameLines.length - 1) * 15
  const locationHeight = (locationLines.length - 1) * 11
  const height = 74 + nameHeight + locationHeight + note
  const x = pin.lng > 120 ? -210 : pin.lng < -120 ? 10 : -100
  const top = pin.lat > 35 ? 14 : -height - 14
  return { height, locationLines, nameHeight, nameLines, note, top, x }
}
