def score_itinerary(itinerary: dict, budget: int):
    score = 0

    # Budget fit
    if itinerary["total_cost"] <= budget:
        score += 5
    else:
        score -= 5

    # Risk penalty
    score -= len(itinerary.get("risks", [])) * 2

    # Comfort bonus
    if itinerary["hotel"]["tier"] == "luxury":
        score += 3
    elif itinerary["hotel"]["tier"] == "balanced":
        score += 2
    else:
        score += 1

    return score


def recommend_best(triple_itinerary: dict, budget: int):
    best = None
    best_score = -10**9
    scores = {}

    for tier, itin in triple_itinerary.items():
        s = score_itinerary(itin, budget)
        scores[tier] = s
        if s > best_score:
            best_score = s
            best = tier

    return {
        "recommended_tier": best,
        "scores": scores
    }
