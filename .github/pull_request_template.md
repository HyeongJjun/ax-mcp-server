<!-- 제목: feat|fix|docs|chore|refactor|test: 한 줄 요약  (dev → main 은 release: 요약) -->

## 무엇을 바꿨나

## 왜

## 확인
- [ ] CI 통과 (branch-flow, python, web)
- [ ] 검색·프롬프트를 바꿨다면 평가 전후 수치:
- [ ] API 형식(`app/api/schemas.py`)을 바꿨다면 `npm run gen:api` 결과 포함

## 셀프 리뷰 (Files changed 탭에서 파일마다 Viewed 체크)
- [ ] 의도와 다른 변경, 디버그 코드, 주석 처리된 코드가 없다
- [ ] `.env`·토큰·개인정보가 없다 (로그 입력은 `mask()`를 거친다)
- [ ] 새 동작에 테스트가 있다
- [ ] 남긴 리뷰 코멘트를 모두 Resolve 했다
