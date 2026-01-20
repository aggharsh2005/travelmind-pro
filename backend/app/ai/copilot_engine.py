def apply_command(itinerary: dict, command: str):
    cmd = command.lower()

    # Hotel upgrade / downgrade
    if "upgrade" in cmd and itinerary["hotel"]["tier"] != "luxury":
        itinerary["hotel"]["tier"] = "luxury"
    elif "downgrade" in cmd and itinerary["hotel"]["tier"] != "budget":
        itinerary["hotel"]["tier"] = "budget"

    # Budget hint (simple)
    if "budget" in cmd and "reduce" in cmd:
        itinerary["total_cost"] -= 10000

    return itinerary
