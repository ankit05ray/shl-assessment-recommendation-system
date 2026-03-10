import pandas as pd
from retrieval import recommend

# ===== CONFIG =====
TEST_FILE = "Gen_AI Dataset.xlsx"   # change if CSV
TEST_SHEET = "Test-Set"

OUTPUT_CSV = "test_predictions.csv"
TOP_K = 5                           # or 10 (choose ONE)

# ==================

def main():
    # Load test queries
    df = pd.read_excel(TEST_FILE, sheet_name=TEST_SHEET)

    # SHL test file usually has a column named 'query'
    queries = df["Query"].tolist()


    rows = []

    for q in queries:
        print(f"Processing query: {q[:60]}...")

        results = recommend(q, k=TOP_K)

        # Extract URLs only
        urls = results["URL"].tolist()

        # Join using pipe |
        prediction_str = "|".join(urls)

        rows.append({
            "query": q,
            "predictions": prediction_str
        })

    # Save CSV
    out_df = pd.DataFrame(rows)
    out_df.to_csv(OUTPUT_CSV, index=False)

    print(f"\n✅ Saved predictions to {OUTPUT_CSV}")
    print(f"Total queries: {len(rows)}")

if __name__ == "__main__":
    main()
