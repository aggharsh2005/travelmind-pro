def explain_decision(recommended_tier: str, scores: dict, budget: int):
    reason = []

    if recommended_tier == "balanced":
        reason.append("Best balance of comfort and cost")
    elif recommended_tier == "budget_saver":
        reason.append("Safest option within budget")
    elif recommended_tier == "luxury":
        reason.append("Highest comfort despite higher cost")

    reason.append(f"Fits budget of {budget}" if scores[recommended_tier] >= 0
                  else f"Selected despite budget pressure")

    return " | ".join(reason)
