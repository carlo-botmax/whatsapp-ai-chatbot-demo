"""WhatsApp chatbot webhook — simplified portfolio sample.

Routing order (fast, deterministic first):
  greeting -> menu
  order text -> quote engine -> confirm -> pickup/delivery -> closing
  anything else -> LLM fallback (guardrailed) or human handoff
"""
from flask import Flask, request

from llm_fallback import llm_reply
from quote_engine import load_prices, quote

app = Flask(__name__)
PRICES, DISCOUNT = load_prices()

GREETING = (
    "Hello! Welcome. I can quote prices, take your order, "
    "or help with delivery. What would you like today?"
)


@app.post("/webhook")
def webhook():
    msg = (request.json or {}).get("text", "").strip()
    low = msg.lower()

    if low in {"hi", "hello", "hola", "buenas"}:
        return {"reply": GREETING}

    lines, total, unknown = quote(low, PRICES, DISCOUNT)
    if lines and not unknown:
        body = "\n".join(lines)
        return {"reply": f"{body}\nTOTAL: ${total:,.0f} - pickup or delivery?"}
    if unknown:
        return {"reply": "Let me check that with the team and get back to you."}

    reply = llm_reply(msg, context={"prices": PRICES})
    return {"reply": reply or "A team member will help you in a moment."}


if __name__ == "__main__":
    app.run(port=8080)
