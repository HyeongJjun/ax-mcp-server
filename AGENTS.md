# AGENTS.md

이 저장소에서 일하는 사람과 AI 에이전트가 지킬 규칙.

## 구조

| 경로 | 내용 |
| --- | --- |
| `app/config.py` | 환경변수 (pydantic-settings) |
| `app/knowledge/` | 규정 검색 (BM25). 기존 RAG와 만나는 유일한 지점 |
| `data/rules/` | 검색 대상 규정 문서. `## 제N조(제목)` 하나가 검색 조각 하나 |
| `app/mcp_server.py` | MCP 툴 정의. 클라이언트(Claude Code, Slack)는 여기만 부른다 |
| `app/intake/` | 요청 접수 (Notion) |
| `app/slack/` | Slack 봇 |
| `app/logs/` | 툴 호출 로그, 개인정보 마스킹 |
| `app/api/` | 웹용 조회 API (FastAPI, 읽기 전용). 형식은 `schemas.py` |
| `web/` | 대시보드 (React + TypeScript + Vite). API 타입은 자동 생성 |
| `evaluation/` | 평가셋과 실행기 |
| `docs/adr/` | 설계 결정 기록 |

## 명령어

```powershell
uv sync                                  # 의존성 설치
uv run pytest                            # 테스트
uv run ruff check .                      # 린트
uv run ruff format .                     # 포맷
uv run python -m app.mcp_server          # MCP 서버 (http://127.0.0.1:8000/mcp)
uv run python -m app.slack.bot           # Slack 봇
uv run python -m app.api.main            # 조회 API (http://127.0.0.1:8001/api)
uv run python -m evaluation.rag.run      # 검색 평가

cd web
npm run dev                              # 대시보드 (http://localhost:5173)
npm run gen:api                          # app/api/schemas.py를 바꾼 뒤 TS 타입 다시 생성
npm run lint ; npm test ; npm run build
```

## 규칙

- 쓰기 툴은 draft를 만든 뒤 사람이 확정해야만 실행한다. LLM이 혼자 Notion에 쓰지 않는다
- 근거를 못 찾으면 지어내지 않고 모른다고 답한다
- 검색이나 프롬프트를 바꾸면 평가를 다시 돌리고, 수치가 오른 변경만 남긴다
- `.env`와 토큰은 커밋하지 않는다. 새 환경변수는 `.env.example`에 이름만 추가한다
- 로그에 남기는 입력은 `app/logs/mask.py`로 마스킹한다
- `web/src/api/schema.d.ts`와 `web/openapi.json`은 직접 고치지 않는다. API 형식을 바꾸면 `npm run gen:api` 결과를 같이 커밋한다 (CI가 비교한다)
- 웹과 조회 API는 읽기만 한다. 쓰기는 Slack 버튼 → MCP `create_request`로만
- 브랜치: `feat/…` → PR → `dev` → PR → `main`. `dev`와 `main`에 직접 push하지 않는다. `main` 병합이 배포다
  - 작업 브랜치: `dev`에서 `feat/…`, `fix/…`, `docs/…`, `chore/…`로 만든다. PR 제목은 `feat: 요약`처럼 같은 접두어
  - `작업 브랜치 → dev`: 셀프 리뷰 후 **Squash and merge** (dev에는 PR 하나가 커밋 하나)
  - `dev → main`: 제목 `release: 요약`, **Create a merge commit**. main에는 dev와 `hotfix/…`만 들어간다 (CI `branch-flow`가 막는다)
  - `hotfix/…`: `main`에서 만들어 `main`에 병합한 뒤, `main → dev` PR로 되돌려 맞춘다
  - 혼자 하는 저장소라 승인 수는 0. 대신 PR 템플릿의 셀프 리뷰 체크와 CI 통과가 병합 조건이다
  - 커밋·PR에 AI 공동작업자(`Co-Authored-By`) 줄을 넣지 않는다
