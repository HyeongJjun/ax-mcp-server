# Day 3~4: slack-bolt Socket Mode 봇
# 1. app_mention / message.im → 스레드에 "확인 중…" 먼저 올리기
# 2. conversations.replies로 스레드 기록을 messages로 만들기
# 3. MCP 서버(search_docs, draft_request만)를 툴로 넘겨 Claude 호출
# 4. draft가 나오면 [등록] [취소] 버튼 → 버튼 핸들러가 create_request 호출
