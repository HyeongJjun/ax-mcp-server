from evaluation.rag.run import score


def test_score_ranks():
    ranked = [["a.csv", "b.csv"], ["x.csv", "b.csv"], ["y.csv"]]
    result = score(ranked, ["a.csv", "b.csv", "z.csv"])
    assert result["n"] == 3
    assert result["hit@1"] == 1 / 3
    assert result["hit@5"] == 2 / 3
    assert result["mrr"] == (1 + 0.5) / 3
