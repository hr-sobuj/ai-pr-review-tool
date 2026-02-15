from fastapi import FastAPI
from app.schemas import ReviewRequest
from app.review_engine import ReviewEngine

app = FastAPI()
engine = ReviewEngine()

@app.post("/review")
def review(request: ReviewRequest):
    return engine.run(request)