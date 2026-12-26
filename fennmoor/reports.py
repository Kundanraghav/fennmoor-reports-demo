REPORTS = [
    {"id": 1, "title": "Weekly freight index", "tier": "free"},
    {"id": 2, "title": "Port congestion outlook", "tier": "paid"},
]


def visible(tier: str) -> list[dict]:
    return [r for r in REPORTS if r["tier"] == "free" or tier == "paid"]
