import { describe, expect, it } from 'vitest'

import type { EcosystemWeb, WebNode } from '@foodweb/schema'

import {
  buildDependencyChains,
  CHAIN_NODE_BUDGET,
  connectionCount,
  oneHopVisibleSet,
  sortedNeighbors,
  transitivePreyClosure,
} from './focus'

/**
 * Test web shaped like a small real one:
 *
 *   eagle ──▶ (eats) fish ──▶ (eats) bug ──▶ (eats) algae
 *     │                     ╲──▶ (eats) grass
 *     └──▶ (eats) snail ──▶ (eats) detritus
 */
function node(id: string, trophicLevel: number): WebNode {
  return {
    id,
    displayName: id,
    kind: 'species',
    trophicLevel,
    functionalRole: trophicLevel === 1 ? 'producer' : 'intermediate-consumer',
    description: 'test',
    layout: { x: 50, y: 50 },
  }
}

function fixture(): EcosystemWeb {
  return {
    meta: {
      id: 'test-web',
      name: 'Test Web',
      location: 'Nowhere',
      biome: 'marine',
      lat: 0,
      lng: 0,
      provenance: 'composite',
      citations: ['Test citation'],
      sourceUrl: 'https://example.com',
      licenseNote: 'Test',
      curator: 'Test',
      dateCurated: '2026-01-01',
    },
    nodes: [
      node('algae', 1),
      node('grass', 1),
      node('detritus', 1),
      node('bug', 2),
      node('snail', 2),
      node('fish', 3),
      node('eagle', 4),
    ],
    edges: [
      { prey: 'algae', predator: 'bug', weight: 0.7 },
      { prey: 'detritus', predator: 'bug', weight: 0.3 },
      { prey: 'detritus', predator: 'snail', weight: 1 },
      { prey: 'bug', predator: 'fish', weight: 0.6 },
      { prey: 'grass', predator: 'fish', weight: 0.4 },
      { prey: 'fish', predator: 'eagle', weight: 0.8 },
      { prey: 'snail', predator: 'eagle', weight: 0.2 },
    ],
  }
}

describe('oneHopVisibleSet', () => {
  it('contains exactly the focused node plus direct prey and predators', () => {
    const visible = oneHopVisibleSet(fixture(), 'fish')
    expect(visible).toEqual(new Set(['fish', 'bug', 'grass', 'eagle']))
  })

  it('is just the node itself when it has no links', () => {
    expect(oneHopVisibleSet(fixture(), 'missing')).toEqual(new Set(['missing']))
  })
})

describe('connectionCount', () => {
  it('counts every edge touching the node, both directions', () => {
    const web = fixture()
    expect(connectionCount(web, 'fish')).toBe(3)
    expect(connectionCount(web, 'detritus')).toBe(2)
    expect(connectionCount(web, 'eagle')).toBe(2)
    expect(connectionCount(web, 'algae')).toBe(1)
    expect(connectionCount(web, 'missing')).toBe(0)
  })
})

describe('sortedNeighbors', () => {
  it('sorts prey by descending diet share, qualitative links last', () => {
    const web = fixture()
    web.edges.push({ prey: 'grass', predator: 'bug', qualitative: true })
    const { prey } = sortedNeighbors(web, 'bug')
    expect(prey.map((n) => n.id)).toEqual(['algae', 'detritus', 'grass'])
    expect(prey[2].weight).toBeNull()
  })

  it('splits prey and predators by edge direction', () => {
    const { prey, predators } = sortedNeighbors(fixture(), 'fish')
    expect(prey.map((n) => n.id)).toEqual(['bug', 'grass'])
    expect(predators.map((n) => n.id)).toEqual(['eagle'])
  })
})

describe('transitivePreyClosure', () => {
  it('reaches all the way down to producers', () => {
    expect(transitivePreyClosure(fixture(), 'eagle')).toEqual(
      new Set(['eagle', 'fish', 'snail', 'bug', 'algae', 'grass', 'detritus']),
    )
  })

  it('is cycle-safe', () => {
    const web = fixture()
    web.edges.push({ prey: 'eagle', predator: 'algae', weight: 0.01 })
    const closure = transitivePreyClosure(web, 'eagle')
    expect(closure.has('eagle')).toBe(true)
    expect(closure.size).toBe(7)
  })
})

describe('buildDependencyChains', () => {
  it('traces every path from the focused node down to producers', () => {
    const chain = buildDependencyChains(fixture(), 'eagle')
    expect(chain.focusId).toBe('eagle')
    expect(chain.paths).toHaveLength(4) // via fish×bug/grass and via snail
    for (const path of chain.paths) {
      const first = path.segments[0]
      const last = path.segments[path.segments.length - 1]
      expect(first).toEqual({ type: 'node', id: 'eagle' })
      expect(last.type).toBe('node')
      if (last.type === 'node') {
        expect(['algae', 'grass', 'detritus']).toContain(last.id)
      }
    }
  })

  it('keeps direct prey and producers visible, collapsing runs of >1 intermediate', () => {
    const web: EcosystemWeb = {
      ...fixture(),
      nodes: [
        node('producer', 1),
        node('a', 2),
        node('b', 3),
        node('c', 4),
        node('top', 5),
      ],
      edges: [
        { prey: 'producer', predator: 'a', weight: 1 },
        { prey: 'a', predator: 'b', weight: 1 },
        { prey: 'b', predator: 'c', weight: 1 },
        { prey: 'c', predator: 'top', weight: 1 },
      ],
    }
    const chain = buildDependencyChains(web, 'top')
    expect(chain.paths).toHaveLength(1)
    expect(chain.paths[0].segments).toEqual([
      { type: 'node', id: 'top' },
      { type: 'node', id: 'c' }, // direct prey always renders
      { type: 'collapsed', ids: ['b', 'a'] }, // run of 2 further intermediates
      { type: 'node', id: 'producer' },
    ])
  })

  it('renders short paths without any collapsing', () => {
    const chain = buildDependencyChains(fixture(), 'fish')
    const toAlgae = chain.paths.find((path) =>
      path.segments.some((s) => s.type === 'node' && s.id === 'algae'),
    )!
    expect(toAlgae.segments).toEqual([
      { type: 'node', id: 'fish' },
      { type: 'node', id: 'bug' },
      { type: 'node', id: 'algae' },
    ])
  })

  it('never renders more nodes than the budget', () => {
    // Fan-out web: one top consumer eating five chains of three.
    const nodes = [node('top', 5)]
    const edges = []
    for (let i = 0; i < 5; i++) {
      nodes.push(node(`mid${i}`, 4), node(`low${i}`, 3), node(`deep${i}`, 2), node(`base${i}`, 1))
      edges.push(
        { prey: `mid${i}`, predator: 'top', weight: 0.2 },
        { prey: `low${i}`, predator: `mid${i}`, weight: 1 },
        { prey: `deep${i}`, predator: `low${i}`, weight: 1 },
        { prey: `base${i}`, predator: `deep${i}`, weight: 1 },
      )
    }
    const chain = buildDependencyChains({ ...fixture(), nodes, edges }, 'top')
    expect(chain.nodeCount).toBeLessThanOrEqual(CHAIN_NODE_BUDGET)
    const rendered = new Set<string>()
    for (const path of chain.paths) {
      for (const segment of path.segments) {
        if (segment.type === 'node') rendered.add(segment.id)
      }
    }
    expect(rendered.size).toBe(chain.nodeCount)
  })

  it('collapses further rather than exceeding the budget', () => {
    const chain = buildDependencyChains(fixture(), 'eagle', 4)
    expect(chain.nodeCount).toBeLessThanOrEqual(4)
    expect(chain.pathsCapped).toBe(false)
    // Every rendered path still reaches a producer.
    for (const path of chain.paths) {
      const last = path.segments[path.segments.length - 1]
      expect(last.type).toBe('node')
    }
  })

  it('caps simple-path enumeration on dense cyclic webs without exceeding the budget', () => {
    // 12 omnivorous nodes all eating each other and two producers: millions of
    // simple paths from top down to base1/base2, with cycles throughout.
    const nodes = [node('base1', 1), node('base2', 1)]
    const edges = []
    for (let i = 0; i < 10; i++) nodes.push(node(`omni${i}`, 2 + (i % 4)))
    nodes.push(node('top', 5))
    for (const consumer of [...nodes.slice(2).map((n) => n.id), 'top']) {
      edges.push({ prey: 'base1', predator: consumer, qualitative: true })
      edges.push({ prey: 'base2', predator: consumer, qualitative: true })
      for (const prey of nodes.slice(2).map((n) => n.id)) {
        if (prey !== consumer) edges.push({ prey, predator: consumer, qualitative: true })
      }
    }
    const chain = buildDependencyChains({ ...fixture(), nodes, edges }, 'top')
    expect(chain.pathsCapped).toBe(true)
    expect(chain.nodeCount).toBeLessThanOrEqual(CHAIN_NODE_BUDGET)
    expect(chain.paths.length).toBeGreaterThan(0)
    for (const path of chain.paths) {
      const last = path.segments[path.segments.length - 1]
      expect(last.type).toBe('node')
    }
  })

  it('samples every direct prey, renders no duplicate rows and ends at producers on dense webs', () => {
    // Dense cyclic web as above; the focused node also eats one short-chain
    // herbivore that must not be crowded out by the omnivore subtrees.
    const nodes = [node('base1', 1), node('base2', 1), node('herb', 2)]
    const edges = [{ prey: 'base1', predator: 'herb', qualitative: true }]
    for (let i = 0; i < 10; i++) nodes.push(node(`omni${i}`, 2 + (i % 4)))
    nodes.push(node('top', 5))
    const omnis = nodes.filter((n) => n.id.startsWith('omni')).map((n) => n.id)
    for (const consumer of [...omnis, 'top']) {
      edges.push({ prey: 'base1', predator: consumer, qualitative: true })
      edges.push({ prey: 'base2', predator: consumer, qualitative: true })
      for (const prey of omnis) {
        if (prey !== consumer) edges.push({ prey, predator: consumer, qualitative: true })
      }
    }
    edges.push({ prey: 'herb', predator: 'top', qualitative: true })
    const web = { ...fixture(), nodes, edges }
    const chain = buildDependencyChains(web, 'top')
    expect(chain.pathsCapped).toBe(true)
    const rows = chain.paths.map((p) =>
      p.segments.map((s) => (s.type === 'node' ? s.id : `~${s.ids.length}`)).join('>'),
    )
    expect(new Set(rows).size).toBe(rows.length)
    expect(rows).toContain('top>herb>base1')
    const producers = new Set(['base1', 'base2'])
    for (const path of chain.paths) {
      const last = path.segments[path.segments.length - 1]
      expect(last.type === 'node' && producers.has(last.id)).toBe(true)
    }
  })
})
