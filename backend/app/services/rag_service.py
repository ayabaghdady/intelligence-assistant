from pathlib import Path
import pandas as pd
from sentence_transformers import SentenceTransformer
import chromadb

BASE_DIR = Path(__file__).resolve().parents[3]
DATA_PATH = BASE_DIR / "dataset" / "dataset_partial (2).csv"
CHROMA_DIR = BASE_DIR / "vector_store"

embed_model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path=str(CHROMA_DIR))
collection = client.get_or_create_collection(name="tickets")


def load_data():
    df = pd.read_csv(DATA_PATH)

    # منشتغل فقط على عمود text
    df = df.dropna(subset=["text"])

    if "text" not in df.columns:
        raise ValueError(f"Column 'text' not found. Available columns: {list(df.columns)}")

    df["text"] = df["text"].astype(str).str.lower().str.strip()
    df = df[df["text"] != ""]

    # خففنا البيانات كرمال السرعة
    df = df.head(5000)

    return df


def build_vector_store():
    df = load_data()

    documents = df["text"].tolist()
    ids = [str(i) for i in range(len(documents))]

    # احذف القديم
    try:
        client.delete_collection("tickets")
    except:
        pass

    global collection
    collection = client.get_or_create_collection(name="tickets")

    batch_size = 200

    for start in range(0, len(documents), batch_size):
        end = start + batch_size
        batch_docs = documents[start:end]
        batch_ids = ids[start:end]

        batch_embeddings = embed_model.encode(batch_docs).tolist()

        collection.add(
            documents=batch_docs,
            ids=batch_ids,
            embeddings=batch_embeddings
        )

        print(f"Inserted batch {start} -> {min(end, len(documents))}")

    return f"Inserted {len(documents)} documents."


def search(query: str, k: int = 3):
    if collection.count() == 0:
        return []

    query_embedding = embed_model.encode([query]).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=k
    )

    return results["documents"][0]