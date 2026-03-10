from __future__ import annotations

import plotly.express as px


def chart_inflation(df):
    return px.line(df, x="day", y="inflation_index", title="Inflation Index Over Time")


def chart_progression(df):
    return px.line(df, x="day", y="avg_level", title="Average Progression Level")


def chart_revenue(df):
    return px.line(df, x="day", y="revenue", title="Revenue Over Time")


def chart_players(df):
    return px.line(df, x="day", y="active_players", title="Active Players Over Time")


def chart_sources_vs_sinks(df):
    plot_df = df[["day", "total_sources", "total_sinks"]].melt("day")
    return px.bar(plot_df, x="day", y="value", color="variable", barmode="group", title="Sources vs Sinks")


def chart_retention(df):
    return px.line(df, x="day", y="retention_proxy", title="Retention Proxy Over Time")
