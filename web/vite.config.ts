/// <reference types="vitest/config" />
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

export default defineConfig({
  plugins: [react()],
  server: {
    // 개발 중에는 /api를 FastAPI(uv run python -m app.api.main)로 넘긴다. 배포에서는 Caddy가 같은 일을 한다
    proxy: { '/api': 'http://127.0.0.1:8001' },
  },
  test: { environment: 'node' },
})
