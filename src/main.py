from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from reviewer import review_diff

app = FastAPI()


class ReviewRequest(BaseModel):
    diff: str


@app.post("/review")
def review(request: ReviewRequest):
    try:
        comments = review_diff(request.diff)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {"comments": comments}