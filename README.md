# Market Brief

[![License](https://img.shields.io/badge/license-MIT-2EE89A)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9+-2EE89A)](https://python.org)
[![VEROQ](https://img.shields.io/badge/powered%20by-VEROQ-2EE89A)](https://veroq.ai)

Daily market briefing generator -- run on cron, deliver to Slack or Discord via webhook. Powered by [VEROQ](https://veroq.ai).

## Quick Start

```bash
pip install veroq
export VEROQ_API_KEY=vq_live_xxx

# Run manually
python brief.py

# Deliver to Slack/Discord
export WEBHOOK_URL=https://hooks.slack.com/services/xxx
python brief.py
```

## Features

- Morning market overview (indices, movers, sentiment)
- Top movers with context
- Headline verification -- flags questionable claims
- Webhook delivery (Slack, Discord, or any incoming webhook)
- Designed for cron: `0 9 * * 1-5 python brief.py`

## Links

- [VEROQ](https://veroq.ai) | [Python SDK](https://github.com/Veroq-api/veroq-python) | [Cookbook](https://github.com/Veroq-api/veroq-cookbook)