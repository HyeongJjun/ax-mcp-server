import { useState } from 'react'
import Dashboard from './pages/Dashboard.tsx'
import Requests from './pages/Requests.tsx'

const TABS = { dashboard: '대시보드', requests: '요청 목록' } as const
type Tab = keyof typeof TABS

export default function App() {
  const [tab, setTab] = useState<Tab>('dashboard')

  return (
    <>
      <header>
        <h1>ax-mcp-server</h1>
        <nav>
          {(Object.keys(TABS) as Tab[]).map((key) => (
            <button key={key} aria-pressed={tab === key} onClick={() => setTab(key)}>
              {TABS[key]}
            </button>
          ))}
        </nav>
      </header>
      <main>{tab === 'dashboard' ? <Dashboard /> : <Requests />}</main>
    </>
  )
}
