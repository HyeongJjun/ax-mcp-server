import math
import re
from collections import Counter
from functools import cache

from app.knowledge.rules import load_rules

# BM25에서 널리 쓰는 기본값. K1은 반복 단어의 영향, B는 문서 길이 보정의 세기
K1, B = 1.2, 0.75


def tokenize(text: str) -> list[str]:
    """영어와 숫자는 통째로, 한글은 두 글자씩 겹쳐 자른다. "연차휴가를" → 연차, 차휴, 휴가, 가를"""
    tokens = []
    for word in re.findall(r"[0-9a-z]+|[가-힣]+", text.lower()):
        if len(word) == 1 or word.isascii():
            tokens.append(word)
        else:
            tokens += [word[i : i + 2] for i in range(len(word) - 1)]
    return tokens


def bm25(query: str, docs: list[Counter]) -> list[float]:
    """문서마다 질문과 얼마나 겹치는지 점수를 매긴다. docs는 문서별 토큰 개수"""
    average = sum(doc.total() for doc in docs) / len(docs)
    scores = [0.0] * len(docs)
    for token in dict.fromkeys(tokenize(query)):
        found = sum(token in doc for doc in docs)
        rarity = math.log(1 + (len(docs) - found + 0.5) / (found + 0.5))
        for i, doc in enumerate(docs):
            count = doc[token]
            length = 1 - B + B * doc.total() / average
            scores[i] += rarity * count * (K1 + 1) / (count + K1 * length)
    return scores


@cache
def _load() -> tuple[list[dict], list[Counter]]:
    """규정은 처음 한 번만 읽는다. 규정 파일을 바꾸면 서버를 다시 켠다"""
    chunks = load_rules()
    return chunks, [Counter(tokenize(f"{c['source']} {c['title']} {c['text']}")) for c in chunks]


def search(query: str, k: int = 5) -> list[dict]:
    """질문으로 근거 조각을 찾는다. 반환: [{"source", "title", "text", "score"}], 점수 높은 순"""
    # shortcut: 두 글자라도 겹치면 결과가 나온다. 규정에 없는 질문을 거르는 기준은 평가 뒤에 정한다
    chunks, docs = _load()
    ranked = sorted(zip(bm25(query, docs), chunks, strict=True), key=lambda x: x[0], reverse=True)
    return [{**chunk, "score": round(s, 2)} for s, chunk in ranked[: max(k, 0)] if s > 0]
