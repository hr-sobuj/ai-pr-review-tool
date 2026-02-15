from fastapi import FastAPI, HTTPException
from app.schemas import ReviewRequest
from app.review_engine import ReviewEngine

app = FastAPI()
engine = ReviewEngine()


@app.post("/review")
def review(request: ReviewRequest):
    try:
        return engine.run(request)
    except (FileNotFoundError, ValueError) as e:
        # Bad input or invalid git revision/branch -> 400
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        # Log and convert unexpected errors to 500
        raise HTTPException(status_code=500, detail=f"Internal error: {e}")