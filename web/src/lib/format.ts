export function formatMs(ms: number): string {
  return ms < 1000 ? `${ms}ms` : `${(ms / 1000).toFixed(1)}s`
}

export function formatPercent(rate: number): string {
  return `${(rate * 100).toFixed(1)}%`
}
