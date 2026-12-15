"""웹(React)과 주고받는 형식. 여기를 바꾸면 web 타입을 다시 생성한다 (npm run gen:api)."""

from pydantic import BaseModel


class DayCount(BaseModel):
    day: str  # YYYY-MM-DD
    source: str  # slack | claude-code
    calls: int


class ToolLatency(BaseModel):
    tool: str
    p50_ms: int
    p95_ms: int


class LowScoreQuery(BaseModel):
    query: str
    top_score: float
    ts: str


class Stats(BaseModel):
    calls_by_day: list[DayCount]
    latency: list[ToolLatency]
    fail_rate: float
    low_score_queries: list[LowScoreQuery]


class Event(BaseModel):
    ts: str
    kind: str  # tool | llm
    source: str
    name: str
    ok: bool
    error: str | None
    latency_ms: int


class RequestItem(BaseModel):
    title: str
    team: str
    status: str
    notion_url: str
    slack_url: str | None
    created_at: str
