# 검색 평가

최종 프로젝트 `evaluation/rag` 방식 그대로: 정답 문항으로 Hit@k, MRR을 잰다. LLM을 부르지 않아 비용이 0이다.

- `questions.jsonl`: 한 줄에 `{"q": 질문, "expected_source": 정답 문서}`
- `run.py`: `app.knowledge.search`로 각 질문을 검색해 Hit@1, Hit@5, MRR 출력

```powershell
uv run python -m evaluation.rag.run
```

검색이나 데이터를 바꿀 때마다 돌리고, 결과를 README 평가 표에 적는다.
