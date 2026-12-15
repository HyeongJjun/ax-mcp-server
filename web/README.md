# web

ax-mcp-server 대시보드 (React + TypeScript + Vite). 데이터는 FastAPI 조회 API(`app/api`)에서 읽는다.

```powershell
npm install
npm run dev        # http://localhost:5173 (/api는 127.0.0.1:8001로 프록시)
npm run gen:api    # FastAPI 형식이 바뀌면 타입 다시 생성 → src/api/schema.d.ts
npm run lint
npm test
npm run build      # dist/ → 배포 때 Caddy가 서빙
```

API 서버는 레포 루트에서 `uv run python -m app.api.main`으로 띄운다.
