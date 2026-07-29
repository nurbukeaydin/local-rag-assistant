import json
import sqlite3
from math import sqrt
from pathlib import Path

from foundry_local_sdk import Configuration, FoundryLocalManager


DATABASE_PATH = Path("rag.db")
EMBEDDING_MODEL = "qwen3-embedding-0.6b"


def cosine_similarity(vector_a, vector_b):
    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = sqrt(
        sum(value * value for value in vector_a)
    )

    magnitude_b = sqrt(
        sum(value * value for value in vector_b)
    )

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def read_stored_chunks():
    if not DATABASE_PATH.exists():
        raise FileNotFoundError(
            "rag.db bulunamadı. Önce 'python ingest.py' çalıştırılmalıdır."
        )

    with sqlite3.connect(DATABASE_PATH) as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT id, source, chunk_index, content, embedding
            FROM document_chunks
            """
        )

        rows = cursor.fetchall()

    chunks = []

    for document_id, source, chunk_index, content, embedding_text in rows:
        chunks.append(
            {
                "id": document_id,
                "source": source,
                "chunk_index": chunk_index,
                "content": content,
                "embedding": json.loads(embedding_text),
            }
        )

    return chunks


def get_top_chunks(query, embedding_client, top_k=3):
    query_response = embedding_client.generate_embeddings([query])
    query_embedding = query_response.data[0].embedding

    stored_chunks = read_stored_chunks()
    scored_chunks = []

    for chunk in stored_chunks:
        score = cosine_similarity(
            query_embedding,
            chunk["embedding"],
        )

        scored_chunks.append(
            {
                **chunk,
                "score": score,
            }
        )

    scored_chunks.sort(
        key=lambda chunk: chunk["score"],
        reverse=True,
    )

    return scored_chunks[:top_k]


def main():
    query = "How does a RAG system find semantically similar documents?"

    config = Configuration(app_name="local_rag_assistant")
    FoundryLocalManager.initialize(config)

    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(EMBEDDING_MODEL)

    model_loaded = False

    try:
        print("Embedding modeli hazırlanıyor...")
        model.download()

        print("Embedding modeli belleğe yükleniyor...")
        model.load()
        model_loaded = True

        embedding_client = model.get_embedding_client()

        print(f"\nQuery: {query}")
        print("\nEn ilgili chunk'lar:")

        top_chunks = get_top_chunks(
            query,
            embedding_client,
            top_k=3,
        )

        for rank, chunk in enumerate(top_chunks, start=1):
            print(f"\n{rank}. sonuç")
            print(f"Kaynak: {chunk['source']}")
            print(f"Chunk: {chunk['chunk_index']}")
            print(f"Benzerlik: {chunk['score']:.4f}")
            print(f"Metin: {chunk['content']}")

    finally:
        if model_loaded:
            print("\nEmbedding modeli bellekten kaldırılıyor...")
            model.unload()


if __name__ == "__main__":
    main()