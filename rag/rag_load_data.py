import pandas as pd
from langchain.schema import Document

def load_shl_documents(csv_path="data/shl_assessments_cleaned.csv"):
    df = pd.read_csv(csv_path)
    docs = []

    for _, row in df.iterrows():
        text = f"{row['Assessment Name']}. {row['text_for_embedding']}"
        docs.append(
            Document(
                page_content=text,
                metadata={
                    "url": row["URL"],
                    "name": row["Assessment Name"]
                }
            )
        )
    return docs

if __name__ == "__main__":
    docs = load_shl_documents()
    print(f"Loaded {len(docs)} documents")
