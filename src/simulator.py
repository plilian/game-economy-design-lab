from __future__ import annotations

import pandas as pd


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def run_simulation(config: dict) -> pd.DataFrame:
    players_initial = int(config["players"])
    days = int(config["days"])

    active_players = float(players_initial)
    avg_level = 1.0

    rows = []
    cumulative_sources = 0.0
    cumulative_sinks = 0.0

    for day in range(1, days + 1):
        sessions = active_players * float(config["sessions_per_day"])
        missions_done = sessions * int(config["missions_per_session"]) if config["missions_enabled"] else 0.0

        xp_gained = missions_done * float(config["xp_per_mission"]) if config["progression_enabled"] else 0.0
        total_level_gain = xp_gained / max(float(config["xp_to_level_up"]), 1.0)
        avg_level += total_level_gain / max(active_players, 1.0)

        mission_gold = missions_done * float(config["mission_reward"]) * 0.35 if config["missions_enabled"] else 0.0
        daily_bonus_gold = active_players * float(config["daily_bonus"]) if config["daily_bonus_enabled"] else 0.0
        level_up_reward_gold = total_level_gain * float(config["level_up_reward"]) if config["progression_enabled"] else 0.0

        ads_per_user = (float(config["rewarded_ad_cap"]) * 0.35) if config["rewarded_ads_enabled"] else 0.0
        rewarded_ads_gold = active_players * ads_per_user * float(config["rewarded_ad_reward"]) if config["rewarded_ads_enabled"] else 0.0

        total_sources = mission_gold + daily_bonus_gold + level_up_reward_gold + rewarded_ads_gold

        # Sinks calibrated so score does not collapse to zero under normal presets.
        upgrade_users = active_players * 0.40 if config["upgrades_enabled"] else 0.0
        upgrade_spend = upgrade_users * float(config["upgrade_cost"]) * 2.0 if config["upgrades_enabled"] else 0.0

        shop_users = active_players * 0.55
        shop_spend = shop_users * float(config["shop_item_cost"]) * 1.8

        gacha_users = active_players * 0.25 if config["gacha_enabled"] else 0.0
        gacha_spend = gacha_users * float(config["gacha_cost"]) * 2.0 if config["gacha_enabled"] else 0.0

        total_sinks = upgrade_spend + shop_spend + gacha_spend

        cumulative_sources += total_sources
        cumulative_sinks += total_sinks
        inflation_index = cumulative_sources / max(cumulative_sinks, 1.0)
        affordability = total_sources / max(total_sinks, 1.0)

        cost_pressure = 0.0
        if config["missions_enabled"] and config["mission_reward"] > 0:
            cost_pressure = float(config["upgrade_cost"]) / max(float(config["mission_reward"]) * 10.0, 1.0)

        inflation_pressure = max(inflation_index - 1.15, 0.0) * 0.015
        progression_bonus = float(config["progression_satisfaction"]) * 0.012
        frustration_penalty = cost_pressure * float(config["frustration_sensitivity"]) * 0.02
        churn_rate = clamp(float(config["base_churn"]) + inflation_pressure + frustration_penalty - progression_bonus, 0.005, 0.18)

        payers = active_players * float(config["payer_conversion"]) if config["iap_enabled"] else 0.0
        revenue = (payers * float(config["avg_payer_spend"])) / 30.0 if config["iap_enabled"] else 0.0

        arpdau = revenue / max(active_players, 1.0)
        arppu = revenue / max(payers, 1.0) if payers > 0 else 0.0

        rows.append(
            {
                "day": day,
                "active_players": active_players,
                "sessions": sessions,
                "missions_done": missions_done,
                "avg_level": avg_level,
                "mission_gold": mission_gold,
                "daily_bonus_gold": daily_bonus_gold,
                "level_up_reward_gold": level_up_reward_gold,
                "rewarded_ads_gold": rewarded_ads_gold,
                "total_sources": total_sources,
                "upgrade_spend": upgrade_spend,
                "shop_spend": shop_spend,
                "gacha_spend": gacha_spend,
                "total_sinks": total_sinks,
                "inflation_index": inflation_index,
                "payers": payers,
                "revenue": revenue,
                "arpdau": arpdau,
                "arppu": arppu,
                "churn_rate": churn_rate,
                "retention_proxy": active_players / players_initial,
                "affordability": affordability,
            }
        )

        active_players = active_players * (1.0 - churn_rate)

    return pd.DataFrame(rows)
