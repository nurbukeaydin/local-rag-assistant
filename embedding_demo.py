from foundry_local_sdk import Configuration, FoundryLocalManager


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

    finally:
        print("\nModel bellekten kaldırılıyor...")
        model.unload()


if __name__ == "__main__":
    main()