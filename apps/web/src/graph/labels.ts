export interface LabelRect {
  x: number
  y: number
  width: number
  height: number
}

export function labelScaleForViewport(viewScale: number, fontSize = 11, minimum = 11): number {
  return Math.max(1, minimum / (fontSize * viewScale))
}

export function labelsOverlap(a: LabelRect, b: LabelRect, padding = 3): boolean {
  return (
    a.x + padding < b.x + b.width &&
    a.x + a.width - padding > b.x &&
    a.y + padding < b.y + b.height &&
    a.y + a.height - padding > b.y
  )
}
