"""Generate a daily market brief — run on cron, deliver via webhook."""
import json
import os
from veroq import VeroqClient

client = VeroqClient()
webhook_url = os.environ.get("WEBHOOK_URL")

print("Generating morning market brief...\n")

# Market overview
market = client.ask("How is the market doing today? Include major indices and movers")
print(market.get("summary", "No market data available."))

# Top movers
print("\n---\n")
movers = client.ask("Biggest stock market movers today")
print(movers.get("summary", ""))

# Verify a headline
print("\n---\nHeadline verification:")
headlines = client.ask("Top financial news today")
summary = headlines.get("summary", "")
if len(summary) > 30:
    v = client.verify(summary[:200])
    print(f"  {v['verdict'].upper()} ({v['confidence']*100:.0f}%)")

# Send to webhook if configured
if webhook_url:
    import urllib.request
    payload = {
        "text": f"*Morning Market Brief*\n\n{market.get('summary', '')}\n\n*Movers*\n{movers.get('summary', '')}"
    }
    req = urllib.request.Request(webhook_url, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req)
    print("\nBrief sent to webhook.")
