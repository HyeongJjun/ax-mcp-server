# ax-mcp-server · 개인 AX MCP 서버 통합 프로젝트

> **일반 회사 사내 도우미.** 규정 검색(RAG), 업무 요청 접수(Notion), 사용 로그를 **MCP 서버 하나**로 통합해서 Claude Code와 Slack이 같이 씁니다. 업무 요청은 **사람이 확인한 뒤에만** 접수합니다.

## 문제 → 해결 → 결과

| 문제 | 해결 | 결과 |
| --- | --- | --- |
| 규정 질문이 사람에게 몰림 | Slack에서 근거 붙은 답변 | _측정 예정_ |
| 요청이 DM·구두로 흩어짐 | 대화에서 바로 Notion 요청 접수 (버튼 확정) | _측정 예정_ |
| 봇이 잘 되는지 알 수 없음 | 모든 툴 호출 로그 + 대시보드 | _측정 예정_ |

## 구조

```
Claude Code ─┐
             ├─ MCP 서버 (app/mcp_server.py) ── knowledge (BM25) / Notion
Slack 봇 ────┘        └─ 툴 호출 로그 → SQLite ← 조회 API (app/api, FastAPI)
                                                      ↑
                                     웹 대시보드 (web, React + TypeScript)
```

| 영역 | 기술 |
| --- | --- |
| AI 연동 | MCP (mcp 2.x `MCPServer`), Claude API tool use |
| 백엔드 | Python 3.12, uv, FastAPI, pydantic-settings, SQLite |
| 업무 도구 | Slack Bolt (Socket Mode), Notion API |
| 프론트 | React, TypeScript, Vite, TanStack Query, openapi-typescript |
| 품질 | pytest, ruff, oxlint, Vitest, 정답 문항 평가 (Hit@k, MRR) |
| 인프라 | Docker, Caddy, AWS (EC2, ECR, IAM, SSM), GitHub Actions (OIDC) |

| MCP 툴 | 하는 일 | 부수효과 |
| --- | --- | --- |
| `search_docs` | 규정 검색, 근거 조각 반환 | 없음 |
| `draft_request` | 요청 미리보기 생성 | 없음 |
| `create_request` | 확정된 draft를 Notion에 저장 | Notion 페이지 생성 |

## 실행

```powershell
uv sync
copy .env.example .env   # 값 채우기
uv run pytest
uv run python -m app.mcp_server   # MCP 서버 :8000
uv run python -m app.api.main     # 조회 API :8001

cd web ; npm install ; npm run dev   # 대시보드 :5173
```

## 평가

| 지표 | 전 | 후 |
| --- | --- | --- |
| 검색 Hit@5 | | |
| 툴 선택 정확도 | | |
| p95 응답 시간 | | |

## 설계 결정

- [ADR 0001 MCP는 Streamable HTTP로 하나만 띄운다](docs/adr/0001-mcp-http-transport.md)
- [ADR 0002 쓰기는 draft → 사람 확정](docs/adr/0002-draft-then-confirm.md)
- [ADR 0003 로그는 SQLite 한 테이블](docs/adr/0003-sqlite-for-logs.md)
- [ADR 0004 대시보드는 React 정적 빌드 + 읽기 전용 API](docs/adr/0004-react-dashboard.md)

## 출처

`data/rules/`의 회사 규정 4개는 가상 회사 문서이고, 근로기준법은 국가법령정보센터의 원문입니다.

`app/knowledge/`의 검색 방식(한글 두 글자 조각 + BM25)은 SK네트웍스 Family AI 캠프 34기 최종 프로젝트(SKN34-FINAL-1TEAM)의 knowledge 모듈을 참고해 새로 작성했습니다.

회사 규정의 조항별 근거는 [docs/rule-sources.md](docs/rule-sources.md)에 있습니다.
