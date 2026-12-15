# Day 2: notion-client로 요청 DB에 페이지를 만든다
# DB 속성: 제목(title), 팀(select), 상태(select: 접수/진행/완료), 마감일(date), 요청자(rich_text), Slack 링크(url)
# Notion은 초당 3회 제한: 429면 Retry-After만큼 기다렸다 다시 보낸다
