import { CascadeStateIcon } from '@/components/CascadeStateIcon'
import { cascadeStates, colors } from '@/theme/tokens'

const ROLES = [
  { label: 'Producers & detritus', color: colors.trophic.producers },
  { label: 'Primary consumers', color: colors.trophic.primaryConsumers },
  { label: 'Mid-level consumers', color: colors.trophic.midLevel },
  { label: 'Upper-level consumers', color: colors.trophic.upperLevel },
  { label: 'Apex predators', color: colors.trophic.apex },
] as const

export interface LegendBarProps {
  cascadeActive?: boolean
  /** Show the line-width key only when the web has weighted (diet-share) edges. */
  hasWeightedEdges?: boolean
  /** Show the dashed-line key only when the web has qualitative edges. */
  hasQualitativeEdges?: boolean
}

/** Legend bar under the canvas: trophic ramp, edge encodings, energy-flow cue. */
export function LegendBar({
  cascadeActive = false,
  hasWeightedEdges = true,
  hasQualitativeEdges = true,
}: LegendBarProps) {
  return (
    <div
      className="flex flex-wrap items-center gap-x-5 gap-y-2 border-t border-hairline bg-panel px-4 py-2.5 text-[11.5px] text-inkSoft md:px-8"
      aria-label="Legend"
    >
      {ROLES.map((role) => (
        <span key={role.label} className="inline-flex items-center gap-1.5">
          <span
            className="inline-block h-[11px] w-[11px] rounded-full"
            style={{ backgroundColor: role.color }}
          />
          {role.label}
        </span>
      ))}
      {cascadeActive && (
        <>
          <span className="text-[10px] font-semibold uppercase tracking-wider text-muted">
            Ecosystem changes:
          </span>
          {cascadeStates.map((state) => (
            <span
              key={state.id}
              className="inline-flex items-center gap-1.5"
              title={`${state.label}: ${state.description}`}
            >
              <span style={{ color: state.color }}>
                <CascadeStateIcon state={state.id} className="h-[13px] w-[13px]" />
              </span>
              {state.label}
              <span className="text-muted">— {state.description}</span>
            </span>
          ))}
        </>
      )}
      {hasWeightedEdges && (
        <span className="inline-flex items-center gap-1.5">
          <svg width="26" height="6" aria-hidden="true">
            <line x1="0" y1="3" x2="26" y2="3" stroke={colors.edge} strokeWidth="3" />
          </svg>
          Line width = share of diet
        </span>
      )}
      {hasQualitativeEdges && (
        <span className="inline-flex items-center gap-1.5">
          <svg width="26" height="6" aria-hidden="true">
            <line
              x1="0"
              y1="3"
              x2="26"
              y2="3"
              stroke={colors.edge}
              strokeWidth="1.5"
              strokeDasharray="5 4"
            />
          </svg>
          Documented link, strength unquantified
        </span>
      )}
      <span className="ml-auto inline-flex items-center gap-1.5 font-semibold uppercase tracking-wider text-muted">
        <svg
          width="12"
          height="14"
          viewBox="0 0 12 14"
          fill="none"
          stroke="currentColor"
          strokeWidth="1.6"
          aria-hidden="true"
        >
          <path d="M6 12.5v-10M2 5l4-4 4 4" strokeLinecap="round" strokeLinejoin="round" />
        </svg>
        Energy flows upward
      </span>
    </div>
  )
}
