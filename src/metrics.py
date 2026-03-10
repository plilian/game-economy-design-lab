from __future__ import annotations

import math


def summarize_metrics(df):
    last = df.iloc[-1]

    total_revenue = float(df["revenue"].sum())
    avg_arpdau = float(df["arpdau"].mean())
    avg_arppu = float(df["arppu"].replace(0, float("nan")).mean())
    inflation_index = float(last["inflation_index"])
    total_sources = float(df["total_sources"].sum())
    total_sinks = float(df["total_sinks"].sum())
    sink_source_ratio = total_sinks / max(total_sources, 1.0)
    avg_level = float(last["avg_level"])
    retention_proxy = float(last["retention_proxy"])
    churn_risk = float(df["churn_rate"].mean())
    affordability = float(df["affordability"].mean())
    payer_conversion = float(df["payers"].iloc[0] / max(df["active_players"].iloc[0], 1.0))

    if math.isnan(avg_arppu):
        avg_arppu = 0.0

    return {
        "total_revenue": total_revenue,
        "avg_arpdau": avg_arpdau,
        "avg_arppu": avg_arppu,
        "inflation_index": inflation_index,
        "sink_source_ratio": sink_source_ratio,
        "avg_level": avg_level,
        "retention_proxy": retention_proxy,
        "churn_risk": churn_risk,
        "payer_conversion": payer_conversion,
        "affordability": affordability,
        "total_sources": total_sources,
        "total_sinks": total_sinks,
    }
