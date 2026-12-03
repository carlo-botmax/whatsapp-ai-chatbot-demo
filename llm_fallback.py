"""Guardrailed LLM fallback (sample).

Free-text messages that the deterministic flow cannot handle may be answered
by a language model — with hard rules:

1. The model NEVER invents prices. Any total it wants to send is re-checked
   against the price list by the guard before sending.
2. Payments are never confirmed by the bot.
3. Deliveries are never created by the bot; a human confirms first.
"""


def price_guard(message_text, allowed_totals):
    """Return True only if every $ amount in the text is an allowed total."""
    import re

    amounts = re.findall(r"\$\s?([\d,]+(?:\.\d+)?)", message_text)
    return all(float(a.replace(",", "")) in allowed_totals for a in amounts)


def llm_reply(user_text, context):
    """Placeholder: call your LLM provider here and pass the reply through
    price_guard() before sending. Returns None -> human handoff."""
    return None
