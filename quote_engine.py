"""Deterministic quote engine (sample).

Parses a free-text order such as "10 kg tomatoes, 3 kg onions" and prices it
from a JSON price list. Prices NEVER come from a language model: if a product
is unknown, the engine says so and a human takes over.
"""
import json
import re

ORDER_ITEM = re.compile(r"(\d+(?:\.\d+)?)\s*kg\s+([a-z ]+?)(?=,|$)")


def load_prices(path="prices_sample.json"):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return data["prices"], data.get("volume_discount_per_kg_from_10kg", 0)


def parse_order(text, known_products):
    """Return (items, unknown) where items = [(product, kg), ...]."""
    items, unknown = [], []
    for qty, name in ORDER_ITEM.findall(text.lower()):
        name = name.strip()
        if name in known_products:
            items.append((name, float(qty)))
        else:
            unknown.append(name)
    return items, unknown


def quote(text, prices, discount_from_10kg):
    items, unknown = parse_order(text, prices)
    lines, total = [], 0.0
    for name, kg in items:
        unit = prices[name] - (discount_from_10kg if kg >= 10 else 0)
        subtotal = unit * kg
        total += subtotal
        lines.append(f"{name.title()} | {kg:g} kg x ${unit:g} = ${subtotal:,.0f}")
    return lines, total, unknown
