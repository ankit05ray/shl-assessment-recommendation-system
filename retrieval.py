import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("data/shl_assessments_cleaned.csv")
emb = np.load("data/embeddings/embeddings.npy")

model = SentenceTransformer("all-MiniLM-L6-v2")

def recommend(query, k=10):
    q_emb = model.encode([query])
    sims = cosine_similarity(q_emb, emb)[0]

    df2 = df.copy()
    df2["score"] = sims

    # FILTER: keep only Individual / valid assessments
    df2 = df2[df2["assessment_type"].notna()]

    # SORT + LIMIT
    df2 = df2.sort_values("score", ascending=False)

    # Ensure min 5, max 10
    return df2.head(k)[["Assessment Name", "URL", "score"]]


if __name__ == "__main__":
    q = "Consultant role involving talent assessment and analytics"
    result = recommend(q, k=5)
    print(result)
