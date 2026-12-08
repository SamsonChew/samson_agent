import math

from miracle_agent.tools import _ranking_metrics, _return_stats


def test_return_stats_flat():
    s = _return_stats([100, 100, 100])
    assert s["ann_volatility"] == 0 and s["sharpe"] is None and s["max_drawdown"] == 0


def test_return_stats_drawdown():
    s = _return_stats([100, 120, 60, 90])
    assert math.isclose(s["max_drawdown"], -0.5)


def test_ranking_perfect():
    m = _ranking_metrics(["a", "b", "c"], ["a", "b"], k=2)
    assert m["ndcg@2"] == 1.0 and m["mrr"] == 1.0 and m["recall@2"] == 1.0


def test_ranking_miss():
    m = _ranking_metrics(["x", "y"], ["a"], k=2)
    assert m["ndcg@2"] == 0.0 and m["mrr"] == 0.0
