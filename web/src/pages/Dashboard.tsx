import { useQuery } from '@tanstack/react-query'
import { api } from '../api/client.ts'
import { formatMs, formatPercent } from '../lib/format.ts'

export default function Dashboard() {
  const stats = useQuery({ queryKey: ['stats'], queryFn: api.stats })

  if (stats.isPending) return <p>불러오는 중…</p>
  if (stats.isError) return <p role="alert">{stats.error.message}</p>

  const { calls_by_day, latency, fail_rate, low_score_queries } = stats.data
  const totalCalls = calls_by_day.reduce((sum, d) => sum + d.calls, 0)

  return (
    <section className="grid">
      <article>
        <h2>호출 수</h2>
        <p className="big">{totalCalls}</p>
        {/* Day 6: 일별·출처별 차트 (Recharts) */}
      </article>

      <article>
        <h2>실패율</h2>
        <p className="big">{formatPercent(fail_rate)}</p>
      </article>

      <article>
        <h2>툴별 응답 시간</h2>
        {latency.length === 0 ? (
          <p className="empty">데이터 없음</p>
        ) : (
          <table>
            <thead>
              <tr><th>툴</th><th>p50</th><th>p95</th></tr>
            </thead>
            <tbody>
              {latency.map((t) => (
                <tr key={t.tool}>
                  <td>{t.tool}</td><td>{formatMs(t.p50_ms)}</td><td>{formatMs(t.p95_ms)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </article>

      <article>
        <h2>검색 점수가 낮은 질문</h2>
        {low_score_queries.length === 0 ? (
          <p className="empty">데이터 없음</p>
        ) : (
          <ol>
            {low_score_queries.map((q) => (
              <li key={q.ts}>{q.query} <small>({q.top_score.toFixed(2)})</small></li>
            ))}
          </ol>
        )}
      </article>
    </section>
  )
}
