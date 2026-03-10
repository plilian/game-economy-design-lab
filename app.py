from __future__ import annotations

import streamlit as st

from src.charts import (
    chart_inflation,
    chart_players,
    chart_progression,
    chart_retention,
    chart_revenue,
    chart_sources_vs_sinks,
)
from src.insights import generate_insights
from src.metrics import summarize_metrics
from src.presets import PRESETS
from src.scoring import score_economy, score_monetization, score_overall, score_progression
from src.simulator import run_simulation


st.set_page_config(page_title="Game Economy Design Lab", page_icon="🎮", layout="wide")

CUSTOM_CSS = """
<style>
.block-container {padding-top: 1.5rem; padding-bottom: 2rem;}
.hero {
    padding: 1.1rem 1.2rem;
    border: 1px solid rgba(120,120,120,0.25);
    border-radius: 18px;
    background: linear-gradient(180deg, rgba(70,70,90,0.10), rgba(20,20,20,0.04));
    margin-bottom: 1rem;
}
.hero h1 {margin: 0 0 0.2rem 0; font-size: 2.2rem;}
.hero p {margin: 0.25rem 0; opacity: 0.92;}
.brandbar {
    padding: 0.85rem 1rem;
    border-radius: 14px;
    background: rgba(80,80,120,0.08);
    border: 1px solid rgba(120,120,120,0.2);
    margin-bottom: 1rem;
}
.small-muted {opacity: 0.8; font-size: 0.95rem;}
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

st.markdown(
    """
<div class="hero">
  <h1>🎮 Game Economy Design Lab</h1>
  <p>Interactive F2P balancing simulator for testing progression, monetization, retention, and economy health.</p>
  <p class="small-muted">Built by Parham Lilian</p>
</div>
""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<div class="brandbar">
<strong>Parham Lilian</strong> · 
<a href="https://parhamlilian.com" target="_blank">parhamlilian.com</a> · 
<a href="https://linkedin.com/in/parhamlilian" target="_blank">LinkedIn</a> · 
<a href="https://github.com/plilian" target="_blank">GitHub</a>
</div>
""",
    unsafe_allow_html=True,
)

with st.expander("What this tool is and how to use it", expanded=True):
    st.markdown(
        """
This dashboard helps you test how a game's economy setup behaves before implementing it.

**What it does**
- simulates active players over time
- estimates economy sources and sinks
- projects progression, revenue, churn, and retention proxies
- scores the setup from economy, progression, and monetization angles

**How to use it**
1. Choose a preset from the sidebar.
2. Adjust the toggles and values for your game.
3. Review the KPI cards, charts, and score summaries.
4. Use the diagnostics to see where the setup looks healthy or risky.

This is an MVP simulation tool, so the outputs are directional and decision-support oriented rather than production forecasting.
"""
    )

preset_name = st.sidebar.selectbox("Preset", list(PRESETS.keys()))
preset = PRESETS[preset_name]

st.sidebar.header("Core Setup")
game_name = st.sidebar.text_input("Game name", preset["game_name"])
players = st.sidebar.number_input("Players", min_value=100, value=preset["players"], step=100)
days = st.sidebar.slider("Simulation days", 7, 180, preset["days"])
sessions_per_day = st.sidebar.slider("Sessions/day", 1.0, 10.0, float(preset["sessions_per_day"]), 0.1)
missions_per_session = st.sidebar.slider("Missions/session", 1, 10, preset["missions_per_session"])

st.sidebar.header("Feature Toggles")
energy_enabled = st.sidebar.checkbox("Energy system", value=preset["energy_enabled"])
missions_enabled = st.sidebar.checkbox("Missions", value=preset["missions_enabled"])
daily_bonus_enabled = st.sidebar.checkbox("Daily rewards", value=preset["daily_bonus_enabled"])
progression_enabled = st.sidebar.checkbox("Progression", value=preset["progression_enabled"])
upgrades_enabled = st.sidebar.checkbox("Upgrades", value=preset["upgrades_enabled"])
iap_enabled = st.sidebar.checkbox("IAP", value=preset["iap_enabled"])
rewarded_ads_enabled = st.sidebar.checkbox("Rewarded Ads", value=preset["rewarded_ads_enabled"])
gacha_enabled = st.sidebar.checkbox("Gacha", value=preset["gacha_enabled"])

st.sidebar.header("Economy")
mission_reward = st.sidebar.number_input("Mission reward", min_value=0, value=preset["mission_reward"])
daily_bonus = st.sidebar.number_input("Daily bonus", min_value=0, value=preset["daily_bonus"])
level_up_reward = st.sidebar.number_input("Level-up reward", min_value=0, value=preset["level_up_reward"])
upgrade_cost = st.sidebar.number_input("Upgrade cost", min_value=0, value=preset["upgrade_cost"])
shop_item_cost = st.sidebar.number_input("Shop item cost", min_value=0, value=preset["shop_item_cost"])
rewarded_ad_reward = st.sidebar.number_input("Rewarded ad reward", min_value=0, value=preset["rewarded_ad_reward"])
rewarded_ad_cap = st.sidebar.slider("Rewarded ad cap/day", 0, 10, preset["rewarded_ad_cap"])
gacha_cost = st.sidebar.number_input("Gacha cost", min_value=0, value=preset["gacha_cost"])

st.sidebar.header("Monetization")
payer_conversion = st.sidebar.slider("Payer conversion", 0.0, 0.20, float(preset["payer_conversion"]), 0.001)
avg_payer_spend = st.sidebar.slider("Avg payer spend", 0.0, 100.0, float(preset["avg_payer_spend"]), 0.5)

st.sidebar.header("Behaviour")
base_churn = st.sidebar.slider("Base churn", 0.0, 0.20, float(preset["base_churn"]), 0.001)
frustration_sensitivity = st.sidebar.slider("Frustration sensitivity", 0.0, 1.0, float(preset["frustration_sensitivity"]), 0.01)
progression_satisfaction = st.sidebar.slider("Progression satisfaction", 0.0, 1.0, float(preset["progression_satisfaction"]), 0.01)
xp_per_mission = st.sidebar.number_input("XP per mission", min_value=0, value=preset["xp_per_mission"])
xp_to_level_up = st.sidebar.number_input("XP to level up", min_value=1, value=preset["xp_to_level_up"])

config = {
    "game_name": game_name,
    "players": players,
    "days": days,
    "energy_enabled": energy_enabled,
    "missions_enabled": missions_enabled,
    "daily_bonus_enabled": daily_bonus_enabled,
    "progression_enabled": progression_enabled,
    "upgrades_enabled": upgrades_enabled,
    "iap_enabled": iap_enabled,
    "rewarded_ads_enabled": rewarded_ads_enabled,
    "gacha_enabled": gacha_enabled,
    "sessions_per_day": sessions_per_day,
    "missions_per_session": missions_per_session,
    "mission_reward": mission_reward,
    "daily_bonus": daily_bonus,
    "level_up_reward": level_up_reward,
    "upgrade_cost": upgrade_cost,
    "shop_item_cost": shop_item_cost,
    "payer_conversion": payer_conversion,
    "avg_payer_spend": avg_payer_spend,
    "rewarded_ad_reward": rewarded_ad_reward,
    "rewarded_ad_cap": rewarded_ad_cap,
    "gacha_cost": gacha_cost,
    "base_churn": base_churn,
    "frustration_sensitivity": frustration_sensitivity,
    "progression_satisfaction": progression_satisfaction,
    "xp_per_mission": xp_per_mission,
    "xp_to_level_up": xp_to_level_up,
}

df = run_simulation(config)
metrics = summarize_metrics(df)

economy_score = score_economy(metrics)
progression_score = score_progression(metrics)
monetization_score = score_monetization(metrics)
overall_score = score_overall(metrics)
insights = generate_insights(metrics)

st.subheader(f"Simulation Output — {game_name}")

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Revenue", f"${metrics['total_revenue']:,.0f}")
c2.metric("ARPDAU", f"${metrics['avg_arpdau']:.3f}")
c3.metric("ARPPU", f"${metrics['avg_arppu']:.2f}")
c4.metric("Inflation Index", f"{metrics['inflation_index']:.2f}")
c5.metric("Retention Proxy", f"{metrics['retention_proxy']:.1%}")

c6, c7, c8, c9, c10 = st.columns(5)
c6.metric("Sink/Source Ratio", f"{metrics['sink_source_ratio']:.2f}")
c7.metric("Avg Level", f"{metrics['avg_level']:.1f}")
c8.metric("Churn Risk", f"{metrics['churn_risk']:.1%}")
c9.metric("Affordability", f"{metrics['affordability']:.2f}")
c10.metric("Overall Score", f"{overall_score:.1f}/100")

left, right = st.columns([2, 1])

with left:
    st.subheader("Executive Summary")
    for item in insights:
        st.write(f"- {item}")

with right:
    st.subheader("Health Scores")
    st.progress(int(economy_score), text=f"Economy Score: {economy_score:.1f}")
    st.progress(int(progression_score), text=f"Progression Score: {progression_score:.1f}")
    st.progress(int(monetization_score), text=f"Monetization Score: {monetization_score:.1f}")

overview_tab, economy_tab, diagnostics_tab, about_tab = st.tabs(
    ["Overview", "Economy", "Diagnostics", "About"]
)

with about_tab:
    st.markdown(
        """
### About this project
This tool was created by **Parham Lilian** as a private interactive game economy simulator.

It is designed to explore:
- progression balance
- source vs sink pressure
- monetization trade-offs
- player stability and churn

**Links**
- Website: https://parhamlilian.com
- LinkedIn: https://linkedin.com/in/parhamlilian
- GitHub: https://github.com/plilian
"""
    )

with overview_tab:
    st.plotly_chart(chart_players(df), use_container_width=True)
    st.plotly_chart(chart_progression(df), use_container_width=True)
    st.plotly_chart(chart_revenue(df), use_container_width=True)

with economy_tab:
    st.plotly_chart(chart_inflation(df), use_container_width=True)
    st.plotly_chart(chart_sources_vs_sinks(df), use_container_width=True)
    st.plotly_chart(chart_retention(df), use_container_width=True)

with diagnostics_tab:
    st.dataframe(df.tail(15), use_container_width=True)
    st.caption("Last 15 simulated days")
