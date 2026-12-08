"""Tools the agent can call. Add new ones here and register them in TOOLS."""

from __future__ import annotations

import json

import numpy as np
from anthropic import beta_tool


def _return_stats(prices: list[float], periods_per_year: int = 252) -> dict:
    p = np.asarray(prices, dtype=float)
    if p.size < 2:
        raise ValueError("need at least 2 prices")
    r = np.diff(np.log(p))
    vol = r.std(ddof=1) * np.sqrt(periods_per_year) if r.size > 1 else 0.0
    ann_ret = r.mean() * periods_per_year
    curve = np.exp(np.cumsum(r))
    peak = np.maximum.accumulate(np.concatenate([[1.0], curve]))
    mdd = float((np.concatenate([[1.0], curve]) / peak - 1).min())
    return {
        "n_periods": int(r.size),
        "ann_log_return": float(ann_ret),
        "ann_volatility": float(vol),
        "sharpe": float(ann_ret / vol) if vol > 0 else None,
        "max_drawdown": mdd,
    }


@beta_tool
def return_stats(prices: list[float], periods_per_year: int = 252) -> str:
    """Compute annualised return, volatility, Sharpe and max drawdown from a price series.

    Args:
        prices: Price series in chronological order.
        periods_per_year: Sampling frequency, e.g. 252 for daily, 52 weekly, 12 monthly.
    """
    try:
        return json.dumps(_return_stats(prices, periods_per_year))
    except ValueError as e:
        return json.dumps({"error": str(e)})


def _ranking_metrics(ranked_ids: list[str], relevant_ids: list[str], k: int = 10) -> dict:
    rel = set(relevant_ids)
    top = ranked_ids[:k]
    hits = [1.0 if i in rel else 0.0 for i in top]
    dcg = sum(h / np.log2(i + 2) for i, h in enumerate(hits))
    idcg = sum(1.0 / np.log2(i + 2) for i in range(min(len(rel), k)))
    first = next((i for i, h in enumerate(hits) if h), None)
    return {
        "k": k,
        f"precision@{k}": sum(hits) / k,
        f"recall@{k}": sum(hits) / len(rel) if rel else 0.0,
        f"ndcg@{k}": dcg / idcg if idcg else 0.0,
        "mrr": 1.0 / (first + 1) if first is not None else 0.0,
    }


@beta_tool
def ranking_metrics(ranked_ids: list[str], relevant_ids: list[str], k: int = 10) -> str:
    """Evaluate a recommendation ranking: precision@k, recall@k, NDCG@k and MRR.

    Args:
        ranked_ids: Item ids in the order the recommender ranked them.
        relevant_ids: Ground-truth relevant item ids.
        k: Cutoff for the @k metrics.
    """
    return json.dumps(_ranking_metrics(ranked_ids, relevant_ids, k))


TOOLS = [return_stats, ranking_metrics]
