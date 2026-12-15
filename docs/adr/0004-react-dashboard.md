# 0004. 대시보드는 React 정적 빌드 + 읽기 전용 API

- 상태: 채택 (Streamlit 대체)
- 날짜: 2026-12-16

## 배경
처음에는 Streamlit으로 SQLite를 바로 읽으려 했다. 포트폴리오에서 프론트까지 보여주고, 화면과 서버의 형식을 타입으로 묶고 싶었다.

## 결정
- 화면: React + TypeScript + **Vite**. 빌드 결과(정적 파일)를 Caddy가 서빙한다
- 데이터: FastAPI 조회 API(`app/api`)가 SQLite를 읽어 JSON으로 준다. **읽기만** 한다
- 형식: FastAPI 형식(`openapi.json`)에서 TS 타입을 자동 생성한다. 커밋된 타입과 다르면 CI가 실패한다

## 대안
- Streamlit: 가장 빠르지만 프론트 역량을 보여주기 어렵고, 화면과 데이터 형식이 코드로 분리되지 않는다
- Next.js: 서버 렌더링이 필요 없는 대시보드에 Node 서버 컨테이너가 하나 더 생긴다. 최종 프로젝트에서 이미 써 봤다

## 결과
컨테이너는 늘지 않는다(API는 Python 이미지 재사용, 웹은 Caddy가 서빙). 4차 프로젝트의 "화면·서버 응답 형식 불일치" 문제를 처음부터 막는다.
openapi-typescript가 TypeScript 5만 지원해서 웹은 TypeScript 5.9로 고정했다 (Vite 템플릿 기본은 7).
