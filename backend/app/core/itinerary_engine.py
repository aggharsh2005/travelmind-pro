from app.core.risk_engine import detect_risks
from app.core.budget_optimizer import optimize_by_budget
from app.services.travel_data import FLIGHTS, HOTELS, ACTIVITIES

def _build_itinerary(days: int, tier: str):
    flight = FLIGHTS[0]
    hotel = next(h for h in HOTELS if h["tier"] == tier)

    itinerary_days = []
    for day in range(1, days + 1):
        activity = next((a for a in ACTIVITIES if a["day"] == day), None)
        itinerary_days.append({
            "day": day,
            "activity": activity["name"] if activity else "Free Day"
        })

    total_cost = (
        flight["price"]
        + hotel["price_per_night"] * days
        + sum(a["price"] for a in ACTIVITIES if a["day"] <= days)
    )

    return {
    "tier": tier,
    "flight": flight,
    "hotel": hotel,
    "days": itinerary_days,
    "total_cost": total_cost,
    "risks": detect_risks({
        "hotel": hotel,
        "days": itinerary_days,
        "total_cost": total_cost
    })
}


def generate_triple_tier_itinerary(days: int):
    return {
        "budget_saver": _build_itinerary(days, "budget"),
        "balanced": _build_itinerary(days, "balanced"),
        "luxury": _build_itinerary(days, "luxury")
    }
def generate_with_budget(days: int, budget: int):
    triple = generate_triple_tier_itinerary(days)
    return optimize_by_budget(triple, budget)