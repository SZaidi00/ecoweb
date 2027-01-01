import { describe, expect, it } from 'vitest'

import type { CascadeResult } from '@foodweb/cascade'

import { cascadeReducer, INITIAL_CASCADE_STATE } from './cascadeState'

const result: CascadeResult = {
  removedId: 'giraffe',
  waves: [],
  finalStates: {},
  summary: [],
}

describe('cascadeReducer', () => {
  it('runs and completes a removal', () => {
    const armed = cascadeReducer(INITIAL_CASCADE_STATE, { type: 'arm' })
    const running = cascadeReducer(armed, { type: 'start', result })
    const waved = cascadeReducer(running, { type: 'wave', index: 2 })
    const done = cascadeReducer(waved, { type: 'complete' })
    expect(armed.phase).toBe('arming')
    expect(running).toEqual({ phase: 'running', result, visibleWave: 0 })
    expect(done).toEqual({ phase: 'done', result, visibleWave: 2 })
  })

  it('clears a completed result when the route changes or the ecosystem is restored', () => {
    const done = cascadeReducer(
      cascadeReducer(INITIAL_CASCADE_STATE, { type: 'start', result }),
      { type: 'complete' },
    )
    expect(cascadeReducer(done, { type: 'reset' })).toEqual(INITIAL_CASCADE_STATE)
  })

  it('clears an old result when arming another removal', () => {
    const done = cascadeReducer(INITIAL_CASCADE_STATE, { type: 'start', result })
    expect(cascadeReducer(done, { type: 'arm' })).toEqual({
      phase: 'arming',
      result: null,
      visibleWave: 0,
    })
  })
})
