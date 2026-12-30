import json
from collections import Counter

from app.knowledge.rules import load_rules
from evaluation.rag.run import QUESTIONS


def test_every_article_is_loaded_once():
    chunks = load_rules()
    counts = Counter(c["source"].rsplit(" ", 1)[0] for c in chunks)

    assert counts == {
        "인사 규정": 17,
        "총무 규정": 12,
        "IT 규정": 13,
        "재무 규정": 17,
        "근로기준법": 127,
    }
    assert len({c["source"] for c in chunks}) == len(chunks)
    assert all(c["title"] and c["text"] for c in chunks)


def test_chunk_keeps_all_paragraphs():
    leave = next(c for c in load_rules() if c["source"] == "인사 규정 제12조")

    assert leave["title"] == "연차휴가의 신청과 승인"
    assert leave["text"].startswith("① 연차휴가를 사용하려는 직원은 사용일 3영업일 전까지")
    assert "\n② " in leave["text"] and "\n③ " in leave["text"]


def test_expected_sources_exist():
    sources = {c["source"] for c in load_rules()}
    rows = [json.loads(line) for line in QUESTIONS.read_text(encoding="utf-8").splitlines() if line]

    assert [r["expected_source"] for r in rows if r["expected_source"] not in sources] == []
