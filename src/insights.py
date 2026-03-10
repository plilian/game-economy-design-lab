from __future__ import annotations


def generate_insights(metrics):
    insights = []

    if metrics["inflation_index"] > 1.2:
        insights.append("Soft currency generation is outpacing sinks, increasing long-term inflation risk.")
    elif metrics["inflation_index"] < 0.9:
        insights.append("Sinks may be too aggressive relative to rewards, which can slow progression.")
    else:
        insights.append("The economy is in a relatively balanced inflation range.")

    if metrics["churn_risk"] > 0.08:
        insights.append("Churn pressure is high. The setup may feel punishing or unstable for players.")
    elif metrics["churn_risk"] < 0.04:
        insights.append("Churn pressure is relatively controlled under this setup.")

    if metrics["retention_proxy"] < 0.25:
        insights.append("Long-term player stability is weak, so progression or reward pacing may need revision.")
    elif metrics["retention_proxy"] > 0.4:
        insights.append("Retention looks relatively healthy for this simulation horizon.")

    if metrics["avg_arpdau"] > 0.05 and metrics["retention_proxy"] < 0.3:
        insights.append("Revenue is improving, but likely at the cost of long-term player stability.")

    if metrics["affordability"] > 1.3:
        insights.append("Players appear to earn currency faster than they spend it, which may reduce economy tension.")
    elif metrics["affordability"] < 0.9:
        insights.append("Players may struggle to afford sinks consistently, increasing frustration risk.")

    return insights or ["The current balance looks relatively stable for an MVP simulation."]
