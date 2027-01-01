/**
 * Ecosystem route: #/web/:webId
 *
 * Loads one web on demand from data/webs/, validates it against the
 * schema, builds a GraphModel, and renders the full-web GraphView with the
 * species focus view (Phase 3) and cascade mode (Phase 4): arm removal from
 * the web panel or the species panel, watch the staggered ripple of effects
 * with a synced plain-language summary, restore instantly to compare.
 */

import { useCallback, useEffect, useReducer, useRef, useState } from 'react'
import { Link, useNavigate, useParams, useSearchParams } from 'react-router-dom'

import { CASCADE_DISCLAIMER, GraphModel, simulateRemoval } from '@foodweb/cascade'
import { ecosystemWebSchema } from '@foodweb/schema'

import { Breadcrumbs } from '@/components/Breadcrumbs'
import { CascadePanel } from '@/components/CascadePanel'
import { ChainOverlay } from '@/components/ChainOverlay'
import { GraphCanvas } from '@/components/GraphCanvas'
import { LegendBar } from '@/components/LegendBar'
import { SpeciesPanel } from '@/components/SpeciesPanel'
import { WebPanel } from '@/components/WebPanel'
import type { GraphView } from '@/graph/GraphView'
import { cascadeReducer, INITIAL_CASCADE_STATE } from '@/lib/cascadeState'
import { loadRawWeb } from '@/lib/webData'
import { colors } from '@/theme/tokens'

function prefersReducedMotion(): boolean {
  return window.matchMedia('(prefers-reduced-motion: reduce)').matches
}

/** Webs load on demand (lazy chunk per web), so the model arrives async. */
type LoadState = 'loading' | 'error' | { model: GraphModel }

export function WebPage() {
  const { webId } = useParams<{ webId: string }>()

  const [loadState, setLoadState] = useState<LoadState>('loading')

  useEffect(() => {
    if (!webId) {
      setLoadState('error')
      return
    }
    let cancelled = false
    setLoadState('loading')
    pushedFocusRef.current = false
    loadRawWeb(webId)
      .then((raw) => {
        if (cancelled) return
        const parsed = raw === undefined ? null : ecosystemWebSchema.safeParse(raw)
        setLoadState(parsed?.success ? { model: new GraphModel(parsed.data) } : 'error')
      })
      .catch(() => {
        if (!cancelled) setLoadState('error')
      })
    return () => {
      cancelled = true
    }
  }, [webId])

  const model = typeof loadState === 'object' ? loadState.model : null

  // Focus lives in the URL (?focus=<nodeId>) so browser back steps
  // species → full web → biome → landing, and a focus view is deep-linkable.
  const [searchParams, setSearchParams] = useSearchParams()
  const navigate = useNavigate()
  const focusParam = searchParams.get('focus')
  const focusedId = model && focusParam && model.getNode(focusParam) ? focusParam : null
  // True when the current history entry is a focus entry we pushed in-app —
  // then clearing focus is a history pop, mirroring the browser back button.
  const pushedFocusRef = useRef(false)

  const [chainOpen, setChainOpen] = useState(false)
  const [motion, setMotion] = useState(() => !prefersReducedMotion())
  const [showAllLinks, setShowAllLinks] = useState(false)

  const [{ phase: cascadePhase, result: cascadeResult, visibleWave }, dispatchCascade] = useReducer(
    cascadeReducer,
    INITIAL_CASCADE_STATE,
  )
  const viewRef = useRef<GraphView | null>(null)

  useEffect(() => {
    viewRef.current?.clearCascade()
    dispatchCascade({ type: 'reset' })
    setChainOpen(false)
  }, [webId])

  // Cascade visuals own the canvas; a stale ?focus= param (e.g. via browser
  // back mid-cascade) must not dim the cascade state.
  const cascadeVisible = cascadePhase === 'running' || cascadePhase === 'done'

  // The URL is the source of truth: applying focus here covers browser
  // back/forward and deep links. Canvas taps call model.focus() themselves;
  // re-applying the same focus is a no-op.
  useEffect(() => {
    const id = cascadeVisible ? null : focusedId
    model?.focus(id)
    if (!id) setChainOpen(false)
  }, [model, focusedId, cascadeVisible])

  const clearFocus = useCallback(() => {
    model?.focus(null)
    setChainOpen(false)
    if (!searchParams.has('focus')) return
    if (pushedFocusRef.current) {
      pushedFocusRef.current = false
      navigate(-1)
    } else {
      // Deep-linked focus: no in-app entry to pop, just strip the param.
      setSearchParams({}, { replace: true })
    }
  }, [model, searchParams, navigate, setSearchParams])

  const pushFocus = useCallback(
    (id: string) => {
      if (searchParams.get('focus') === id) return
      if (searchParams.has('focus')) {
        // Refocus: replace, so clearing never walks through past species.
        setSearchParams({ focus: id }, { replace: true })
      } else {
        pushedFocusRef.current = true
        setSearchParams({ focus: id })
      }
    },
    [searchParams, setSearchParams],
  )

  const onFocusChange = useCallback(
    (id: string | null) => {
      // An empty-canvas tap while arming cancels cascade mode.
      if (id === null && cascadePhase === 'arming') dispatchCascade({ type: 'reset' })
      if (id) pushFocus(id)
      else clearFocus()
    },
    [cascadePhase, pushFocus, clearFocus],
  )

  // Sidebar/chain-overlay refocus (canvas taps come through onFocusChange).
  const focusNode = pushFocus

  /** Enter cascade mode: the next node click is the removal target. */
  const armCascade = useCallback(() => {
    viewRef.current?.clearCascade()
    clearFocus()
    dispatchCascade({ type: 'arm' })
  }, [clearFocus])

  /** Run the removal simulation for a picked target (click, chip, or Enter). */
  const removeSpecies = useCallback(
    (id: string) => {
      if (!model) return
      const result = simulateRemoval(model.web, id)
      clearFocus()
      viewRef.current?.clearCascade()
      dispatchCascade({ type: 'start', result })
      viewRef.current?.playCascade(result, {
        onWave: (index) => dispatchCascade({ type: 'wave', index }),
        onComplete: () => dispatchCascade({ type: 'complete' }),
      })
    },
    [model, clearFocus],
  )

  /** Instant restore (<100ms repaint) — fast enough to compare removals. */
  const restoreEcosystem = useCallback(() => {
    viewRef.current?.clearCascade()
    dispatchCascade({ type: 'reset' })
  }, [])

  // Escape cancels cascade arming without removing anything; otherwise it
  // exits focus mode (empty-canvas click and the breadcrumb also do).
  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      if (event.key !== 'Escape') return
      if (cascadePhase === 'arming') dispatchCascade({ type: 'reset' })
      else if (cascadePhase === 'idle') clearFocus()
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [clearFocus, cascadePhase])

  if (loadState === 'loading') {
    return (
      <div className="flex h-full items-center justify-center">
        <div className="max-w-md rounded-xl border border-hairline bg-panel p-8 text-center">
          <p className="text-sm text-ink">Loading ecosystem…</p>
        </div>
      </div>
    )
  }

  if (!model) {
    return (
      <div className="flex h-full items-center justify-center">
        <div className="max-w-md rounded-xl border border-hairline bg-panel p-8 text-center">
          <h1 className="font-heading text-xl font-semibold">Ecosystem not found</h1>
          <p className="mt-2 text-sm text-inkSoft">
            {webId
              ? `No validated web named “${webId}” exists in data/webs/.`
              : 'No ecosystem selected.'}
          </p>
          <Link to="/debug/webs" className="mt-4 inline-block text-sm font-medium text-canopy">
            Inspect available web data →
          </Link>
        </div>
      </div>
    )
  }

  const focusedNode = !cascadeVisible && focusedId ? model.getNode(focusedId) : null

  const hint =
    cascadePhase === 'arming'
      ? 'Cascade mode: click the species you want to remove. Esc to cancel.'
      : cascadePhase === 'running'
        ? 'Watch the effects ripple outward, wave by wave.'
        : cascadePhase === 'done'
          ? 'Cascade complete. Restore the ecosystem, or remove another species to compare.'
          : focusedNode
            ? 'Only direct dependencies stay lit. Click empty space to clear.'
            : 'Hover a species to preview its links — click to see what it eats and what eats it.'

  return (
    <section aria-label={model.web.meta.name} className="flex min-h-full flex-col md:h-full">
      <Breadcrumbs
        biome={model.web.meta.biome}
        webName={model.web.meta.name}
        focusedName={focusedNode?.node.displayName ?? null}
        onClearFocus={clearFocus}
      />

      <div className="flex flex-col md:min-h-0 md:flex-1 md:flex-row">
        <div className="relative h-[55vh] min-h-[320px] w-full min-w-0 flex-none md:h-auto md:min-h-0 md:flex-1">
          <GraphCanvas
            model={model}
            particlesEnabled={motion}
            showAllLinks={showAllLinks}
            onFocusChange={onFocusChange}
            interactionMode={
              cascadePhase === 'arming'
                ? 'cascade-target'
                : cascadeVisible
                  ? 'locked'
                  : 'focus'
            }
            onCascadeTarget={removeSpecies}
            onViewReady={(view) => {
              viewRef.current = view
            }}
          />

          <p className="pointer-events-none absolute left-3 right-3 top-14 mx-auto w-fit rounded-2xl border border-hairline bg-panel/90 px-4 py-2 text-center text-xs text-inkSoft shadow-sm md:left-4 md:right-[260px] md:top-4 min-[1400px]:left-1/2 min-[1400px]:right-auto min-[1400px]:-translate-x-1/2 min-[1400px]:whitespace-nowrap">
            {hint}
          </p>

          {cascadePhase === 'arming' && (
            <p
              role="status"
              className="absolute left-3 right-3 top-[112px] rounded-full px-3.5 py-[7px] text-[11px] font-semibold tracking-[0.5px] text-panel shadow-md md:left-auto md:right-4 md:top-[74px] md:whitespace-nowrap min-[1200px]:top-14"
              style={{ backgroundColor: colors.cascade.severe }}
            >
              CASCADE MODE — click a species to remove it · Esc to cancel
            </p>
          )}

          {focusedId && chainOpen && (
            <ChainOverlay
              model={model}
              focusId={focusedId}
              onFocus={focusNode}
              onClose={() => setChainOpen(false)}
            />
          )}

          <button
            type="button"
            onClick={() => setShowAllLinks((on) => !on)}
            aria-pressed={showAllLinks}
            className="absolute right-[124px] top-3 rounded-full border border-hairline bg-panel/90 px-3.5 py-1.5 text-xs font-medium text-inkSoft shadow-sm transition-colors hover:bg-panel md:right-[130px] md:top-4"
          >
            {showAllLinks ? 'Quiet links' : 'Show all links'}
          </button>
          <button
            type="button"
            onClick={() => setMotion((on) => !on)}
            aria-pressed={motion}
            className="absolute right-3 top-3 rounded-full border border-hairline bg-panel/90 px-3.5 py-1.5 text-xs font-medium text-inkSoft shadow-sm transition-colors hover:bg-panel md:right-4 md:top-4"
          >
            {motion ? 'Pause motion' : 'Resume motion'}
          </button>
        </div>

        <aside className="w-full flex-none border-t border-hairline bg-panel px-[22px] py-6 md:w-[340px] md:overflow-y-auto md:border-l md:border-t-0">
          {cascadeVisible && cascadeResult ? (
            <CascadePanel
              model={model}
              result={cascadeResult}
              visibleWave={visibleWave}
              complete={cascadePhase === 'done'}
              onRestore={restoreEcosystem}
              onRemoveAnother={armCascade}
            />
          ) : focusedNode ? (
            <SpeciesPanel
              model={model}
              node={focusedNode}
              webId={model.web.meta.id}
              chainOpen={chainOpen}
              onToggleChain={() => setChainOpen((open) => !open)}
              onFocus={focusNode}
              onClearFocus={clearFocus}
              onSimulateRemoval={removeSpecies}
            />
          ) : (
            <WebPanel web={model.web} onEnterCascadeMode={armCascade} />
          )}
        </aside>
      </div>

      {cascadeVisible && (
        <div
          role="note"
          className="flex items-center gap-2 border-t border-hairline bg-paper2 px-8 py-[9px] text-[11.5px] text-inkSoft"
        >
          <svg
            viewBox="0 0 24 24"
            fill="none"
            strokeWidth="2"
            className="h-[14px] w-[14px] flex-none"
            style={{ stroke: colors.cascade.severe }}
            aria-hidden="true"
          >
            <path d="M12 9v4m0 4h.01M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z" />
          </svg>
          <span>{CASCADE_DISCLAIMER}</span>
        </div>
      )}

      <LegendBar
        cascadeActive={cascadeVisible}
        hasWeightedEdges={model.web.edges.some((edge) => 'weight' in edge)}
        hasQualitativeEdges={model.web.edges.some((edge) => 'qualitative' in edge)}
      />
    </section>
  )
}
