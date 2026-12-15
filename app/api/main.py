"""웹 대시보드용 조회 API. 읽기만 한다 (쓰기는 Slack 버튼 → MCP create_request로만)."""

from fastapi import FastAPI

from app.api.schemas import Event, RequestItem, Stats

app = FastAPI(title="ax-mcp-server API")


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/stats")
def stats() -> Stats:
    # Day 5: logs.db events 테이블에서 집계
    return Stats(calls_by_day=[], latency=[], fail_rate=0.0, low_score_queries=[])


@app.get("/api/events")
def events(ok: bool | None = None, limit: int = 50) -> list[Event]:
    # Day 5: events 테이블 최근 기록 (ok=false면 에러만)
    return []


@app.get("/api/requests")
def requests() -> list[RequestItem]:
    # Day 7: create_request로 접수된 요청 목록
    return []


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8001)
