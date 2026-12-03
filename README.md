# WhatsApp AI Chatbot — Ordering & Customer Service Demo

A portfolio sample of the kind of AI chatbot systems I build and run in production
for real businesses: a WhatsApp assistant that greets customers, quotes prices from
a live price list, takes orders, and confirms pickup or delivery — 24/7, in seconds.

> **This is a simplified sample built for demonstration.**
> The production systems I operate for clients are private and are not published here.

## What the demo shows

- **Instant greeting with a menu** — the customer always knows what the bot can do.
- **Quote engine** — parses free-text orders ("10 kg tomatoes, 3 kg onions") and
  prices them from a structured price list, with a volume-discount rule.
- **Order flow** — quote → confirm total → pickup or delivery → warm closing.
  Every confirmed quote is logged.
- **LLM fallback pattern** — messages the deterministic flow cannot handle are
  routed to a language-model layer with guardrails: prices only ever come from
  the price list, never from the model.
- **Human handoff** — anything outside the catalog or ambiguous goes to a human,
  never a guessed answer.

## Flow

```
Customer:  Hi
Bot:       Hello! Welcome. I can quote prices, take your order,
           or help with delivery. What would you like today?

Customer:  10 kg tomatoes, 3 kg onions, 2 kg lemons
Bot:       Tomatoes | 10 kg x $47 = $470
           Onions   |  3 kg x $12 = $36
           Lemons   |  2 kg x $18 = $36
           TOTAL: $542 — pickup or delivery?

Customer:  Pickup
Bot:       Done! Your order is confirmed for pickup. See you soon.
```

## Tech

- Python (Flask webhook)
- Deterministic quote engine over a JSON price list
- LLM fallback behind a price guard
- Runs as a small service on a VPS

## Files

| File | Purpose |
| --- | --- |
| `app.py` | Webhook entry point and message routing |
| `quote_engine.py` | Order parsing and pricing from the price list |
| `llm_fallback.py` | Guardrailed LLM fallback for free-text messages |
| `prices_sample.json` | Fictional sample prices (no real business data) |

## About

Built by **Marcos Torres** — AI Agent Builder. I design, deploy and operate
chatbot and automation systems for businesses (WhatsApp, web and Telegram).

## License

Copyright © 2026 Marcos Torres. **All rights reserved.**
See [LICENSE](LICENSE): this code is published for evaluation only and may not
be copied, reused or redistributed without written permission.
