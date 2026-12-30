from collections import Counter

from app.knowledge.search import bm25, search, tokenize


def docs(*texts: str) -> list[Counter]:
    return [Counter(tokenize(t)) for t in texts]


def test_tokenize_makes_korean_bigrams_and_keeps_english_and_numbers():
    assert tokenize("연차휴가를 3일") == ["연차", "차휴", "휴가", "가를", "3", "일"]
    # 영어 뒤에 조사가 붙어도 "VPN" 질문과 만난다
    assert tokenize("VPN으로 접속") == ["vpn", "으로", "접속"]


def test_rare_word_scores_higher_than_common_word():
    rare, common, _ = bm25("병가 직원", docs("병가", "직원", "직원"))
    assert rare > common


def test_shorter_document_scores_higher_for_same_match():
    short, long = bm25("병가", docs("병가 신청", "병가 신청 그리고 관계없는 긴 설명"))
    assert short > long


def test_repeated_word_adds_less_each_time():
    # 길이를 맞춰 반복 횟수의 영향만 본다
    one, two, three = bm25("a", docs("a x x x", "a a x x", "a a a x"))
    assert one < two < three
    assert two - one > three - two


def test_search_returns_sorted_results_up_to_k():
    results = search("VPN", k=2)

    assert 0 < len(results) <= 2
    assert "VPN" in results[0]["text"]
    assert set(results[0]) == {"source", "title", "text", "score"}
    scores = [r["score"] for r in search("휴가 신청", k=5)]
    assert len(scores) == 5 and scores == sorted(scores, reverse=True)


def test_search_returns_nothing_without_overlap():
    assert search("xyzxyz") == []
    assert search("") == []
    assert search("휴가", k=-1) == []
