import json
from pathlib import Path

from app.knowledge.search import search

QUESTIONS = Path(__file__).with_name("questions.jsonl")


def score(ranked_sources: list[list[str]], expected: list[str]) -> dict:
    """질문별 검색 결과 source 목록과 정답으로 Hit@1, Hit@5, MRR을 계산한다."""
    n = len(expected)
    hit1 = hit5 = rr = 0.0
    for sources, answer in zip(ranked_sources, expected, strict=True):
        if answer in sources:
            rank = sources.index(answer) + 1
            hit1 += rank == 1
            hit5 += rank <= 5
            rr += 1 / rank
    return {"n": n, "hit@1": hit1 / n, "hit@5": hit5 / n, "mrr": rr / n}


def main() -> None:
    rows = [json.loads(line) for line in QUESTIONS.read_text(encoding="utf-8").splitlines() if line]
    ranked = [[r["source"] for r in search(row["q"], k=5)] for row in rows]
    print(json.dumps(score(ranked, [row["expected_source"] for row in rows]), indent=2))


if __name__ == "__main__":
    main()
