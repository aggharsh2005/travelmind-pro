def detect_risks(itinerary: dict):
    risks = []

    # Budget edge risk
    if itinerary["total_cost"] > 0.9 * 100000:  # near 1L
        risks.append("Close to budget limit")

    # Comfort risk
    if itinerary["hotel"]["tier"] == "budget":
        risks.append("Low comfort hotel for longer stay")

    # Schedule risk
    if len(itinerary["days"]) >= 3:
        risks.append("Tight schedule may cause fatigue")

    return risks
