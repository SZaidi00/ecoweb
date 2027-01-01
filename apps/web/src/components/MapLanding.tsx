import { useMemo, useState, type ReactNode } from 'react'
import { useNavigate } from 'react-router-dom'
import { ComposableMap, Geographies, Geography, ZoomableGroup } from 'react-simple-maps'
import { feature } from 'topojson-client'
import type { FeatureCollection } from 'geojson'
import type { Topology } from 'topojson-specification'

import type { Biome, WebIndex } from '@foodweb/schema'

import landTopology from '@/assets/land-110m.json'
import { BIOMES, BIOME_ORDER } from '@/lib/biomes'
import { hoverCardLayout } from '@/lib/mapHover'
import {
  declutterMapPins,
  MAP_HEIGHT,
  MAP_WIDTH,
  pinScale,
  type DeclutteredPin,
} from '@/lib/mapPins'
import { colors, fonts } from '@/theme/tokens'

/**
 * Interactive world-map landing (Phase 8). Natural Earth 110m land TopoJSON
 * (public domain, via world-atlas) is bundled at build time — no runtime tile
 * server, no API keys, works fully offline and on GitHub Pages.
 */

const MIN_ZOOM = 1
const MAX_ZOOM = 5

const focusRing =
  'focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-canopy'

/** World-atlas topology parsed once at module load. */
const landTopo = landTopology as unknown as Topology
const land = feature(landTopo, landTopo.objects.land) as unknown as FeatureCollection

function MapPin({
  pin,
  zoom,
  dimmed,
  onHover,
}: {
  pin: DeclutteredPin
  zoom: number
  dimmed: boolean
  onHover: (id: string | null) => void
}) {
  const navigate = useNavigate()
  const hue = colors.biome[pin.biome]
  const open = () => {
    if (!dimmed) navigate(`/web/${pin.id}`)
  }

  return (
    <g transform={`translate(${pin.head[0]}, ${pin.head[1]})`} className="rsm-marker">
      <g transform={`scale(${pinScale(zoom)})`}>
        <g
          role="button"
          data-web-id={pin.id}
          tabIndex={dimmed ? -1 : 0}
          aria-hidden={dimmed}
          aria-label={`Open the ${pin.name} food web`}
          className="cursor-pointer focus-visible:outline focus-visible:outline-2 focus-visible:outline-canopy"
          opacity={dimmed ? 0.15 : 1}
          pointerEvents={dimmed ? 'none' : 'auto'}
          onClick={open}
          onKeyDown={(event) => {
            if (event.key === 'Enter' || event.key === ' ') {
              event.preventDefault()
              open()
            }
          }}
          onMouseEnter={() => onHover(pin.id)}
          onMouseLeave={() => onHover(null)}
          onFocus={() => onHover(pin.id)}
          onBlur={() => onHover(null)}
        >
          <circle r={8} fill="transparent" />
          <circle r={6} fill={hue} stroke={colors.panel} strokeWidth={1.5} />
          <circle r={2.5} fill={colors.panel} />
        </g>
      </g>
    </g>
  )
}

/**
 * For a pin moved aside from a crowded spot: a thin line from the pin to a small
 * dot on the study site itself. Drawn under the pins and never clickable.
 */
function SiteLeader({ pin, zoom, dimmed }: { pin: DeclutteredPin; zoom: number; dimmed: boolean }) {
  const scale = pinScale(zoom)
  return (
    <g
      transform={`translate(${pin.site[0]}, ${pin.site[1]})`}
      data-site-for={pin.id}
      pointerEvents="none"
      aria-hidden
      opacity={dimmed ? 0.15 : 1}
    >
      <line
        x1={0}
        y1={0}
        x2={pin.head[0] - pin.site[0]}
        y2={pin.head[1] - pin.site[1]}
        stroke={colors.inkSoft}
        strokeWidth={1 * scale}
        strokeOpacity={0.75}
      />
      <circle r={1.8 * scale} fill={colors.biome[pin.biome]} stroke={colors.panel} strokeWidth={0.5 * scale} />
    </g>
  )
}

/**
 * Hover/focus card for a pin, drawn in pure SVG (foreignObject content is
 * unreliable inside transformed SVG in some engines). Counter-scaled with the pins.
 */
function HoverCard({ pin, zoom }: { pin: DeclutteredPin; zoom: number }) {
  const layout = hoverCardLayout(pin)

  return (
    <g className="map-hover-card" pointerEvents="none" transform={`scale(${pinScale(zoom)})`}>
      <rect
        x={layout.x}
        y={layout.top}
        width={200}
        height={layout.height}
        rx={10}
        fill={colors.panel}
        stroke={colors.hairline}
        strokeWidth={1}
      />
      {layout.nameLines.map((line, i) => (
        <text
          key={i}
          x={layout.x + 14}
          y={layout.top + 19 + i * 15}
          fontFamily={fonts.heading.join(', ')}
          fontSize={13.5}
          fontWeight={600}
          fill={colors.ink}
        >
          {line}
        </text>
      ))}
      {layout.locationLines.map((line, i) => (
        <text
          key={i}
          x={layout.x + 14}
          y={layout.top + 35 + layout.nameHeight + i * 11}
          fontSize={9.5}
          fill={colors.muted}
        >
          {line}
        </text>
      ))}
      <circle cx={layout.x + 17} cy={layout.top + layout.height - 15} r={2.5} fill={colors.canopy} />
      <text
        x={layout.x + 23}
        y={layout.top + layout.height - 12}
        fontSize={8}
        fontWeight={600}
        letterSpacing={0.8}
        fill={colors.canopy}
      >
        {pin.provenance === 'empirical' ? 'EMPIRICAL STUDY' : 'CURATED COMPOSITE'}
      </text>
      <text
        x={layout.x + 186}
        y={layout.top + layout.height - 12}
        fontSize={8.5}
        textAnchor="end"
        fill={colors.inkSoft}
      >
        {pin.nodeCount} groups
      </text>
      {pin.offset && (
        <text
          x={layout.x + 14}
          y={layout.top + layout.height - 26}
          fontSize={8}
          fontStyle="italic"
          fill={colors.muted}
        >
          moved aside; line leads to the site
        </text>
      )}
    </g>
  )
}

function ZoomButton({
  label,
  onClick,
  disabled,
  children,
}: {
  label: string
  onClick: () => void
  disabled?: boolean
  children: ReactNode
}) {
  return (
    <button
      type="button"
      aria-label={label}
      title={label}
      disabled={disabled}
      onClick={onClick}
      className={`flex h-8 w-8 items-center justify-center border-hairline bg-panel text-ink first:rounded-l-lg last:rounded-r-lg hover:bg-paper2 disabled:opacity-40 ${focusRing} [&:not(:first-child)]:border-l`}
    >
      {children}
    </button>
  )
}

const minusIcon = (
  <svg width="12" height="12" viewBox="0 0 12 12" fill="none" aria-hidden="true">
    <path d="M2 6h8" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
  </svg>
)
const plusIcon = (
  <svg width="12" height="12" viewBox="0 0 12 12" fill="none" aria-hidden="true">
    <path d="M6 2v8M2 6h8" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
  </svg>
)
const resetIcon = (
  <svg width="13" height="13" viewBox="0 0 14 14" fill="none" aria-hidden="true">
    <path
      d="M2 7a5 5 0 1 1 1.5 3.6M2 7V3.5M2 7h3.5"
      stroke="currentColor"
      strokeWidth="1.3"
      strokeLinecap="round"
      strokeLinejoin="round"
    />
  </svg>
)

/** Biome filter pills with per-biome counts; zero-count biomes are disabled. */
function BiomeFilter({
  index,
  active,
  onToggle,
}: {
  index: WebIndex
  active: ReadonlySet<Biome>
  onToggle: (biome: Biome) => void
}) {
  const counts = new Map<Biome, number>()
  for (const entry of index.webs) counts.set(entry.biome, (counts.get(entry.biome) ?? 0) + 1)

  return (
    <div className="flex flex-wrap gap-2" role="group" aria-label="Filter map by biome">
      {BIOME_ORDER.map((biome) => {
        const count = counts.get(biome) ?? 0
        const pressed = active.has(biome)
        return (
          <button
            key={biome}
            type="button"
            disabled={count === 0}
            aria-pressed={pressed}
            onClick={() => onToggle(biome)}
            className={`inline-flex items-center gap-2 rounded-full border px-3 py-1.5 text-[12px] font-medium transition-colors disabled:cursor-not-allowed disabled:opacity-40 ${
              pressed
                ? 'border-canopy bg-canopy text-panel'
                : `border-hairline bg-panel text-inkSoft hover:border-canopy`
            } ${focusRing}`}
          >
            <span
              className="h-2 w-2 rounded-full"
              style={{ background: count === 0 ? colors.edge : colors.biome[biome] }}
            />
            {BIOMES[biome].name}
            <span className={pressed ? 'text-panel/70' : 'text-muted'}>{count}</span>
          </button>
        )
      })}
    </div>
  )
}

/** The atlas map: one pin per ecosystem web, land only, no borders or labels. */
export function MapLanding({ index }: { index: WebIndex }) {
  const [activeBiomes, setActiveBiomes] = useState<ReadonlySet<Biome>>(new Set())
  const [hoveredId, setHoveredId] = useState<string | null>(null)
  const [view, setView] = useState<{ zoom: number; center: [number, number] }>({
    zoom: 1,
    center: [0, 0],
  })
  // Bumping the key remounts ZoomableGroup with the new initial view —
  // how zoom buttons and reset apply their changes.
  const [viewEpoch, setViewEpoch] = useState(0)

  const pins = useMemo(() => declutterMapPins(index.webs, view.zoom), [index.webs, view.zoom])
  const filtering = activeBiomes.size > 0
  const hovered = pins.find((pin) => pin.id === hoveredId) ?? null

  const toggleBiome = (biome: Biome) => {
    setActiveBiomes((prev) => {
      const next = new Set(prev)
      if (next.has(biome)) next.delete(biome)
      else next.add(biome)
      return next
    })
  }

  const applyView = (zoom: number, center: [number, number]) => {
    setView({ zoom, center })
    setViewEpoch((epoch) => epoch + 1)
  }

  return (
    <div>
      <BiomeFilter index={index} active={activeBiomes} onToggle={toggleBiome} />
      <p id="map-instructions" className="sr-only">
        Interactive map of ecosystem locations. Use tab to move between ecosystem pins and enter
        to open a food web. Use the zoom in, zoom out, and reset view buttons to change the map
        view, or scroll to zoom and drag to pan.
      </p>
      <div
        role="application"
        aria-label="World map of ecosystem food webs"
        aria-describedby="map-instructions"
        className="relative mt-4 overflow-hidden rounded-2xl border border-hairline bg-paper"
      >
        <ComposableMap
          width={MAP_WIDTH}
          height={MAP_HEIGHT}
          projection="geoEqualEarth"
          className="rsm-atlas block h-auto w-full"
        >
          <ZoomableGroup
            key={viewEpoch}
            zoom={view.zoom}
            center={view.center}
            minZoom={MIN_ZOOM}
            maxZoom={MAX_ZOOM}
            translateExtent={[
              [-250, -250],
              [MAP_WIDTH + 250, MAP_HEIGHT + 250],
            ]}
            onMoveEnd={({ zoom, coordinates }) => {
              if (typeof zoom === 'number' && coordinates) {
                setView({ zoom, center: coordinates })
              }
            }}
          >
            <Geographies geography={land}>
              {({ geographies }) =>
                geographies.map((geo) => (
                  <Geography
                    key={geo.rsmKey}
                    geography={geo}
                    fill={colors.paper2}
                    stroke={colors.hairline}
                    strokeWidth={0.5}
                    tabIndex={-1}
                  />
                ))
              }
            </Geographies>
            {pins
              .filter((pin) => pin.offset)
              .map((pin) => (
                <SiteLeader
                  key={`site-${pin.id}`}
                  pin={pin}
                  zoom={view.zoom}
                  dimmed={filtering && !activeBiomes.has(pin.biome)}
                />
              ))}
            {[...pins]
              .sort((a, b) => {
                const aDimmed = filtering && !activeBiomes.has(a.biome)
                const bDimmed = filtering && !activeBiomes.has(b.biome)
                return Number(aDimmed) - Number(bDimmed)
              })
              .map((pin) => (
                <MapPin
                  key={pin.id}
                  pin={pin}
                  zoom={view.zoom}
                  dimmed={filtering && !activeBiomes.has(pin.biome)}
                  onHover={setHoveredId}
                />
              ))}
            {hovered && (!filtering || activeBiomes.has(hovered.biome)) && (
              <g transform={`translate(${hovered.head[0]}, ${hovered.head[1]})`} className="rsm-marker">
                <HoverCard pin={hovered} zoom={view.zoom} />
              </g>
            )}
          </ZoomableGroup>
        </ComposableMap>

        <div className="flex items-center justify-end gap-1.5 border-t border-hairline p-2">
          <div className="flex overflow-hidden rounded-lg border border-hairline shadow-sm shadow-ink/5">
            <ZoomButton
              label="Zoom out"
              disabled={view.zoom <= MIN_ZOOM}
              onClick={() => applyView(Math.max(MIN_ZOOM, view.zoom / 1.5), view.center)}
            >
              {minusIcon}
            </ZoomButton>
            <ZoomButton
              label="Zoom in"
              disabled={view.zoom >= MAX_ZOOM}
              onClick={() => applyView(Math.min(MAX_ZOOM, view.zoom * 1.5), view.center)}
            >
              {plusIcon}
            </ZoomButton>
          </div>
          <div className="flex overflow-hidden rounded-lg border border-hairline shadow-sm shadow-ink/5">
            <ZoomButton
              label="Reset view"
              disabled={view.zoom === MIN_ZOOM && view.center[0] === 0 && view.center[1] === 0}
              onClick={() => applyView(MIN_ZOOM, [0, 0])}
            >
              {resetIcon}
            </ZoomButton>
          </div>
        </div>
      </div>
      <p className="mt-2.5 text-[11.5px] text-muted">
        Scroll to zoom · drag to pan · each pin marks the study site of a published food web. Where
        pins crowd together, some are moved aside and a thin line leads back to the site.
      </p>
    </div>
  )
}
