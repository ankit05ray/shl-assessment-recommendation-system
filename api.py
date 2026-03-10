from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from retrieval import recommend

app = FastAPI(
    title="SHL Assessment Recommendation API",
    version="1.0.0",
    description="API to recommend relevant SHL individual assessments based on job descriptions or natural language queries."
)

# -----------------------------
# Enable CORS (for frontend)
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Request Schema
# -----------------------------
class QueryRequest(BaseModel):
    query: str
    k: int = 5


# -----------------------------
# Health Check Endpoint
# -----------------------------
@app.get("/health")
def health_check():
    """
    Health check endpoint to verify API status.
    """
    return {"status": "ok"}


# -----------------------------
# Recommendation Endpoint
# -----------------------------
@app.post("/recommend")
def recommend_assessments(req: QueryRequest):
    """
    Recommend relevant SHL assessments for a given query or job description.
    """

    results = recommend(req.query, k=req.k)
    return results.to_dict(orient="records")
