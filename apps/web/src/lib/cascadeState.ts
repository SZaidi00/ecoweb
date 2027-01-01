import type { CascadeResult } from '@foodweb/cascade'

export type CascadePhase = 'idle' | 'arming' | 'running' | 'done'

export interface CascadeState {
  phase: CascadePhase
  result: CascadeResult | null
  visibleWave: number
}

export const INITIAL_CASCADE_STATE: CascadeState = {
  phase: 'idle',
  result: null,
  visibleWave: 0,
}

export type CascadeAction =
  | { type: 'reset' }
  | { type: 'arm' }
  | { type: 'start'; result: CascadeResult }
  | { type: 'wave'; index: number }
  | { type: 'complete' }

export function cascadeReducer(state: CascadeState, action: CascadeAction): CascadeState {
  switch (action.type) {
    case 'reset':
      return INITIAL_CASCADE_STATE
    case 'arm':
      return { ...INITIAL_CASCADE_STATE, phase: 'arming' }
    case 'start':
      return { phase: 'running', result: action.result, visibleWave: 0 }
    case 'wave':
      return { ...state, visibleWave: action.index }
    case 'complete':
      return { ...state, phase: 'done' }
  }
}
