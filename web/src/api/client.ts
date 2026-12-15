// 타입은 FastAPI 형식에서 자동 생성한다 (npm run gen:api). schema.d.ts는 직접 고치지 않는다
import type { components } from './schema'

export type Stats = components['schemas']['Stats']
export type ApiEvent = components['schemas']['Event']
export type RequestItem = components['schemas']['RequestItem']

async function getJson<T>(path: string): Promise<T> {
  const res = await fetch(path)
  if (!res.ok) throw new Error(`${path} 요청 실패 (${res.status})`)
  return (await res.json()) as T
}

export const api = {
  stats: () => getJson<Stats>('/api/stats'),
  errors: () => getJson<ApiEvent[]>('/api/events?ok=false'),
  requests: () => getJson<RequestItem[]>('/api/requests'),
}
