from math import sqrt

from foundry_local_sdk import Configuration, FoundryLocalManager


def cosine_similarity(vector_a, vector_b):
    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = sqrt(
        sum(a * a for a in vector_a)
    )

    magnitude_b = sqrt(
        sum(b * b for b in vector_b)
    )

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def main():
    config = Configuration(app_name="local_rag_assistant")
    FoundryLocalManager.initialize(config)

    manager = FoundryLocalManager.instance

    print("Embedding modeli hazırlanıyor...")

    model = manager.catalog.get_model("qwen3-embedding-0.6b")

    try:
        model.download(
            lambda progress: print(
                f"\rModel indiriliyor: %{progress:.2f}",
                end="",
                flush=True,
            )
        )

        print("\nModel belleğe yükleniyor...")
        model.load()

        embedding_client = model.get_embedding_client()

        sentences = [
            "Python is a programming language.",
            "SQLite is a lightweight local database.",
            "RAG retrieves relevant information from documents.",
            "An apple is a fruit.",
        ]

        response = embedding_client.generate_embeddings(sentences)

        print("\nEmbedding sonuçları:")

        for index, data in enumerate(response.data):
            embedding = data.embedding

            print(f"\nSentence {index + 1}: {sentences[index]}")
            print(f"Vector dimension: {len(embedding)}")
            print(f"First 5 values: {embedding[:5]}")

        document_embeddings = [
            data.embedding for data in response.data
        ]

        query = "Which sentence is about a database?"

        query_response = embedding_client.generate_embeddings(
            [query]
        )

        query_embedding = query_response.data[0].embedding

        print(f"\nQuery: {query}")
        print("\nCosine similarity scores:")

        similarity_scores = []

        for index, document_embedding in enumerate(
            document_embeddings
        ):
            score = cosine_similarity(
                query_embedding,
                document_embedding,
            )

            similarity_scores.append(score)

            print(
                f"{index + 1}. {sentences[index]} "
                f"-> {score:.4f}"
            )

        best_match_index = max(
            range(len(similarity_scores)),
            key=similarity_scores.__getitem__,
        )

        print("\nBest match:")
        print(sentences[best_match_index])

        print(
            "Similarity score: "
            f"{similarity_scores[best_match_index]:.4f}"
        )

    finally:
        print("\nModel bellekten kaldırılıyor...")
        model.unload()


if __name__ == "__main__":
    main()