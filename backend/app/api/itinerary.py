from app.ai.copilot_engine import apply_command
from app.ai.explain_engine import explain_decision
from app.ai.decision_engine import recommend_best
from fastapi import APIRouter
from app.core.itinerary_engine import generate_triple_tier_itinerary

router = APIRouter(prefix="/itinerary", tags=["Itinerary"])

@router.get("/generate")
def generate(days: int = 3):
    return generate_triple_tier_itinerary(days)

from fastapi import APIRouter
from app.core.itinerary_engine import (
    generate_triple_tier_itinerary,
    generate_with_budget
)

router = APIRouter(prefix="/itinerary", tags=["Itinerary"])

@router.get("/generate")
def generate(days: int = 3):
    return generate_triple_tier_itinerary(days)

@router.get("/optimize")
def optimize(days: int = 3, budget: int = 70000):
    return generate_with_budget(days, budget)

@router.get("/decide")
def decide(days: int = 3, budget: int = 70000):
    triple = generate_triple_tier_itinerary(days)
    decision = recommend_best(triple, budget)

    explanation = explain_decision(
        decision["recommended_tier"],
        decision["scores"],
        budget
    )

    return {
        "recommended_tier": decision["recommended_tier"],
        "scores": decision["scores"],
        "explanation": explanation
    }
@router.post("/copilot")
def copilot(command: str, days: int = 3):
    triple = generate_triple_tier_itinerary(days)
    base = triple["balanced"]  # start from balanced
    updated = apply_command(base, command)

    return {
        "command": command,
        "updated_itinerary": updated
    }


