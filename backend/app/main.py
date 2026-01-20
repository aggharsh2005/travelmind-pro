from fastapi import FastAPI
from app.api import itinerary

app = FastAPI(
    title="TravelMind Pro API",
    version="0.1.0"
)

app.include_router(itinerary.router)

@app.get("/")
def root():
    return {"message": "TravelMind Pro backend running 🚀"}

@app.get("/health")
def health():
    return {"status": "OK"}
