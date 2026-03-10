# Game Economy Design Lab

An interactive Streamlit app for simulating how F2P game economy and monetization decisions affect progression, retention, churn, and economy health.

## Features
- Preset game setups: Midcore RPG, Gacha RPG, Hypercasual Ads
- Interactive controls for economy, monetization, and player behavior
- KPI cards for revenue, ARPDAU, ARPPU, inflation, retention, churn, and health scores
- Charts for players, progression, revenue, inflation, sources vs sinks, and retention
- Intro / usage section built into the UI
- Personal branding links in the app header

## Run locally

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS / Linux:
```bash
source .venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Run the app:
```bash
streamlit run app.py
```

## Deploy
You can deploy this app to Streamlit Community Cloud, Railway, Render, or another Python hosting platform, then point a subdomain such as `lab.parhamlilian.com` to it.

## Links
- Website: https://parhamlilian.com
- LinkedIn: https://linkedin.com/in/parhamlilian
- GitHub: https://github.com/plilian
