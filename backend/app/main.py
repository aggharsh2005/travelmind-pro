from fastapi import FastAPI

app = FastAPI(
    title="TravelMind Pro API",
    version="0.1.0"
)

@app.get("/")
def root():
    return {"message": "TravelMind Pro backend running 🚀"}

@app.get("/health")
def health():
    return {"status": "OK"}
