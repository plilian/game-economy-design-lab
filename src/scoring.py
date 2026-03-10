from __future__ import annotations


def clamp(v, low=0.0, high=100.0):
    return max(low, min(high, v))


def score_economy(metrics):
    # Best around inflation 0.95 to 1.15 and sink/source near 1.
    inflation_penalty = abs(1.05 - metrics["inflation_index"]) * 20
    sink_penalty = abs(1.0 - metrics["sink_source_ratio"]) * 40
    affordability_penalty = max(metrics["affordability"] - 1.25, 0) * 15
    churn_penalty = metrics["churn_risk"] * 120
    raw = 100 - inflation_penalty - sink_penalty - affordability_penalty - churn_penalty
    return round(clamp(raw), 1)


def score_progression(metrics):
    level_bonus = min(metrics["avg_level"] * 9, 45)
    retention_bonus = metrics["retention_proxy"] * 35
    churn_penalty = metrics["churn_risk"] * 160
    raw = 25 + level_bonus + retention_bonus - churn_penalty
    return round(clamp(raw), 1)


def score_monetization(metrics):
    arpdau_bonus = min(metrics["avg_arpdau"] * 1600, 45)
    conversion_bonus = min(metrics["payer_conversion"] * 700, 25)
    retention_bonus = metrics["retention_proxy"] * 20
    raw = 20 + arpdau_bonus + conversion_bonus + retention_bonus
    return round(clamp(raw), 1)


def score_overall(metrics):
    e = score_economy(metrics)
    p = score_progression(metrics)
    m = score_monetization(metrics)
    return round((e * 0.4) + (p * 0.3) + (m * 0.3), 1)
