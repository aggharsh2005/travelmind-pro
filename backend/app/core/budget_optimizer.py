def optimize_by_budget(triple_itinerary: dict, budget: int):
    fit_tiers = {}
    over_budget = {}

    for tier_name, itinerary in triple_itinerary.items():
        cost = itinerary["total_cost"]
        if cost <= budget:
            fit_tiers[tier_name] = itinerary
        else:
            over_budget[tier_name] = {
                "required_budget": cost,
                "excess_amount": cost - budget
            }

    recommendation = None
    if fit_tiers:
        # Prefer highest comfort tier within budget
        for preferred in ["luxury", "balanced", "budget_saver"]:
            if preferred in fit_tiers:
                recommendation = preferred
                break

    return {
        "budget": budget,
        "recommended_tier": recommendation,
        "within_budget": fit_tiers,
        "over_budget": over_budget
    }