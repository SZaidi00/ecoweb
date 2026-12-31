import { useState } from 'react'
import type { CascadeNodeState, CascadeResult, GraphModel } from '@foodweb/cascade'

import { CascadeStateIcon } from '@/components/CascadeStateIcon'
import { cascadeStates, colors } from '@/theme/tokens'

const panelBox =
  'mb-3 rounded-xl border border-hairline bg-paper px-4 py-3.5 text-[13px] leading-relaxed text-inkSoft'
const panelHeading = 'mb-2 text-[10.5px] font-bold uppercase tracking-[0.9px] text-canopy'
const btnBase =
  'mt-2 flex w-full items-center justify-center gap-2 rounded-[10px] px-3 py-2.5 text-[13.5px] font-semibold transition-colors'
const btnGhost = `${btnBase} bg-paper2 text-ink hover:bg-hairline`

export interface CascadePanelProps {
  model: GraphModel
  result: CascadeResult
  /** Waves whose summary lines are visible (streams in sync with the canvas). */
  visibleWave: number
  /** True when the last wave has settled — shows the limitations line. */
  complete: boolean
  onRestore: () => void
  onRemoveAnother: () => void
}

function RestoreIcon() {
  return (
    <svg
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="2"
      className="h-[15px] w-[15px] flex-none"
      aria-hidden="true"
    >
      <path d="M3 12a9 9 0 1 0 2.6-6.4M3 4v5h5" strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  )
}

function FlaskIcon() {
  return (
    <svg
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="2"
      className="h-[15px] w-[15px] flex-none"
      aria-hidden="true"
    >
      <path d="M9 3h6M10 3v5L4.5 18a2 2 0 0 0 1.8 3h11.4a2 2 0 0 0 1.8-3L14 8V3" />
    </svg>
  )
}

/** Summary-card order: most severe first, release last. */
const STATE_ORDER: CascadeNodeState[] = ['collapsed', 'severe', 'stressed', 'released']
/** Names shown per state before the list folds behind "+N more". */
const NAMES_SHOWN = 4

/** A comma-separated name list that folds after NAMES_SHOWN entries. */
function NameList({ names }: { names: string[] }) {
  const [expanded, setExpanded] = useState(false)
  const hidden = names.length - NAMES_SHOWN
  if (hidden <= 0 || expanded) return <>{names.join(', ')}</>
  return (
    <>
      {names.slice(0, NAMES_SHOWN).join(', ')}{' '}
      <button
        type="button"
        onClick={() => setExpanded(true)}
        className="font-semibold text-canopy underline decoration-dotted underline-offset-2"
      >
        +{hidden} more
      </button>
    </>
  )
}

interface CascadeTotals {
  byState: Record<CascadeNodeState, string[]>
  /** Largest cumulative diet share lost by any consumer (0–1). */
  maxLoss: number
  maxLossId: string | null
}

/** Group final states into per-state name lists for the summary card. */
function totals(result: CascadeResult): CascadeTotals {
  const byState: Record<CascadeNodeState, string[]> = {
    collapsed: [],
    severe: [],
    stressed: [],
    released: [],
  }
  for (const [id, state] of Object.entries(result.finalStates)) {
    // Each species is listed once, under its worst state: a consumer that lost
    // food and also lost a predator counts as losing food.
    if (state.loss) byState[state.loss].push(id)
    else if (state.released) byState.released.push(id)
  }
  let maxLoss = 0
  let maxLossId: string | null = null
  for (const [id, state] of Object.entries(result.finalStates)) {
    if (state.dietLostPct !== null && state.dietLostPct > maxLoss) {
      maxLoss = state.dietLostPct
      maxLossId = id
    }
  }
  return { byState, maxLoss, maxLossId }
}

/**
 * Sidebar during a cascade: streams the model's pre-generated plain-language
 * summary lines in sync with the wave animation, then the limitations note.
 * All text comes from CascadeResult — nothing is hardcoded per ecosystem.
 */
export function CascadePanel({
  model,
  result,
  visibleWave,
  complete,
  onRestore,
  onRemoveAnother,
}: CascadePanelProps) {
  const removedName = model.getNode(result.removedId)?.node.displayName ?? result.removedId
  const visibleLines = result.summary.filter((line) => line.wave >= 1 && line.wave <= visibleWave)
  const limitations = result.summary.find((line) => line.wave === -1)
  const nameOf = (id: string) => model.getNode(id)?.node.displayName ?? id
  const finalLossName = (id: string) => {
    const loss = result.finalStates[id]?.dietLostPct
    if (loss === null || loss === undefined) return nameOf(id)
    const pct = Math.round(loss * 100) === 0 ? 'less than 1%' : `${Math.round(loss * 100)}%`
    return `${nameOf(id)} lost ${pct} of its food`
  }
  const { byState, maxLoss, maxLossId } = totals(result)
  const unquantified = model.web.edges.every((edge) => 'qualitative' in edge)
  const stateMeta = Object.fromEntries(cascadeStates.map((state) => [state.id, state]))

  return (
    <div>
      <h2 className="mb-0.5 font-heading text-[22px] font-semibold">Cascade effects</h2>
      <p className="mb-4 text-[12.5px] text-muted">
        {removedName} removed · structural simulation
      </p>

      {complete && (
        <div className={panelBox} aria-live="polite">
          <h3 className={panelHeading}>What happened</h3>
          <div className="mb-3 grid grid-cols-4 gap-1.5">
            {STATE_ORDER.map((state) => (
              <div
                key={state}
                className="rounded-lg bg-panel px-1.5 py-2 text-center"
                style={{ opacity: byState[state].length === 0 ? 0.55 : 1 }}
              >
                <div
                  className="flex items-center justify-center gap-1 text-[20px] font-semibold leading-none"
                  style={{ color: colors.cascade[state] }}
                >
                  <CascadeStateIcon state={state} className="h-[14px] w-[14px]" />
                  {byState[state].length}
                </div>
                <div className="mt-1 text-[10.5px] text-muted">{stateMeta[state]?.label}</div>
              </div>
            ))}
          </div>

          {byState.collapsed.length === 0 && (
            <p className="mb-2 text-[12.5px]">
              <strong className="font-semibold text-ink">No species collapsed.</strong>{' '}
              {maxLossId
                ? `The hardest hit, ${nameOf(maxLossId)}, lost ${Math.round(maxLoss * 100)}% of its food — collapse takes more than 70%.`
                : `Nothing here depended on ${removedName} for food.`}
              {unquantified &&
                ' This study records who eats whom but not how much, so each food source counts as an equal share; consumers with many food sources rarely lose most of their diet to one removal.'}
            </p>
          )}

          <ul className="space-y-1.5">
            {STATE_ORDER.filter((state) => byState[state].length > 0).map((state) => (
              <li key={state} className="text-[12.5px]">
                <span className="font-semibold" style={{ color: colors.cascade[state] }}>
                  {stateMeta[state]?.label}
                </span>
                <span className="text-muted"> — {stateMeta[state]?.description}: </span>
                <NameList names={byState[state].map(state === 'released' ? nameOf : finalLossName)} />
              </li>
            ))}
          </ul>
        </div>
      )}

      <div className="mb-3">
        <button type="button" onClick={onRestore} className={btnGhost}>
          <RestoreIcon />
          Restore ecosystem
        </button>
        {complete && (
          <button type="button" onClick={onRemoveAnother} className={btnGhost}>
            <FlaskIcon />
            Remove another species
          </button>
        )}
      </div>

      <details className={panelBox} open={!complete}>
        <summary className="cursor-pointer text-[10.5px] font-bold uppercase tracking-[0.9px] text-canopy">
          Wave by wave
        </summary>
        {visibleLines.length === 0 ? (
          <p className="mt-2 text-[12.5px] text-muted">Watching the first wave…</p>
        ) : (
          <ul className="mt-2">
            {visibleLines.map((line, i) => (
              <li key={i} className="flex items-baseline gap-2.5 py-[3px] text-[12.5px]">
                {line.state && (
                  <span
                    className="flex-none translate-y-[2px]"
                    style={{ color: colors.cascade[line.state] }}
                  >
                    <CascadeStateIcon state={line.state} className="h-[13px] w-[13px]" />
                  </span>
                )}
                <span className="text-inkSoft">{line.text}</span>
              </li>
            ))}
          </ul>
        )}
      </details>

      {complete && limitations && (
        <p className="mb-3 rounded-xl border border-hairline bg-paper px-4 py-3 text-[12px] italic leading-relaxed text-muted">
          {limitations.text}
        </p>
      )}

    </div>
  )
}
