# Day 5: 모든 툴 호출과 LLM 호출을 이 테이블 하나에 기록한다
SCHEMA = """
CREATE TABLE IF NOT EXISTS events (
  ts TEXT, kind TEXT,          -- 'tool' | 'llm'
  source TEXT,                 -- 'slack' | 'claude-code' (MCP 토큰으로 판별)
  name TEXT,                   -- 툴 이름 또는 모델 id
  ok INTEGER, error TEXT,
  latency_ms INTEGER,
  args TEXT,                   -- mask()를 거친 JSON
  top_score REAL,              -- search_docs 최고 점수 (문서 공백 찾기용)
  in_tok INTEGER, out_tok INTEGER
)
"""
