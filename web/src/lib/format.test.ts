import { describe, expect, it } from 'vitest'
import { formatMs, formatPercent } from './format'

describe('format', () => {
  it('formats milliseconds', () => {
    expect(formatMs(850)).toBe('850ms')
    expect(formatMs(1250)).toBe('1.3s')
  })

  it('formats rates as percent', () => {
    expect(formatPercent(0.0345)).toBe('3.5%')
    expect(formatPercent(0)).toBe('0.0%')
  })
})
