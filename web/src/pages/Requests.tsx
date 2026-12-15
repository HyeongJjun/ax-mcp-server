import { useQuery } from '@tanstack/react-query'
import { api } from '../api/client.ts'

export default function Requests() {
  const requests = useQuery({ queryKey: ['requests'], queryFn: api.requests })

  if (requests.isPending) return <p>불러오는 중…</p>
  if (requests.isError) return <p role="alert">{requests.error.message}</p>
  if (requests.data.length === 0) return <p className="empty">접수된 요청이 없습니다</p>

  return (
    <table>
      <thead>
        <tr><th>제목</th><th>팀</th><th>상태</th><th>접수</th><th>링크</th></tr>
      </thead>
      <tbody>
        {requests.data.map((r) => (
          <tr key={r.notion_url}>
            <td>{r.title}</td>
            <td>{r.team}</td>
            <td>{r.status}</td>
            <td>{r.created_at}</td>
            <td>
              <a href={r.notion_url} target="_blank" rel="noreferrer">Notion</a>
              {r.slack_url && <> · <a href={r.slack_url} target="_blank" rel="noreferrer">Slack</a></>}
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  )
}
