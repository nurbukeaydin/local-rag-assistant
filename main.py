from time import perf_counter

from foundry_local_sdk import Configuration, FoundryLocalManager

from retrieval import get_top_chunks


EMBEDDING_MODEL = "qwen3-embedding-0.6b"
CHAT_MODEL = "phi-3.5-mini"
TOP_K = 3
SIMILARITY_THRESHOLD = 0.55
FALLBACK_ANSWER = "I do not know based on the provided context."


def build_context(chunks):
    """Combine retrieved chunks into a single prompt context."""
    context_parts = []

    for chunk in chunks:
        context_parts.append(
            (
                f"Source: {chunk['source']} "
                f"(chunk {chunk['chunk_index']})\n"
                f"{chunk['content']}"
            )
        )

    return "\n\n".join(context_parts)


def show_retrieved_chunks(chunks):
    """Display retrieved chunks for debugging and verification."""
    print("\n--- RETRIEVED CHUNKS ---")

    for rank, chunk in enumerate(chunks, start=1):
        print(f"\n{rank}. sonuç")
        print(f"Kaynak: {chunk['source']}")
        print(f"Chunk: {chunk['chunk_index']}")
        print(f"Benzerlik: {chunk['score']:.4f}")
        print(f"Metin: {chunk['content']}")


def answer_query(
    user_question,
    embedding_client,
    chat_client,
):
    """Retrieve relevant context and generate a grounded answer."""
    top_chunks = get_top_chunks(
        user_question,
        embedding_client,
        top_k=TOP_K,
    )

    show_retrieved_chunks(top_chunks)

    relevant_chunks = [
        chunk
        for chunk in top_chunks
        if chunk["score"] >= SIMILARITY_THRESHOLD
    ]

    if not relevant_chunks:
        return FALLBACK_ANSWER, []

    context = build_context(relevant_chunks)

    messages = [
        {
            "role": "system",
            "content": (
                "You are a local document question-answering assistant. "
                "Answer only by using the provided context. "
                "Do not use outside knowledge. "
                "If the context does not contain enough information, "
                "say exactly: "
                "'I do not know based on the provided context.' "
                "Keep the answer polite, clear, and concise."
            ),
        },
        {
            "role": "user",
            "content": (
                f"Context:\n{context}\n\n"
                f"Question:\n{user_question}"
            ),
        },
    ]

    response = chat_client.complete_chat(messages)
    answer = response.choices[0].message.content

    sources = []

    for chunk in relevant_chunks:
        source_label = (
            f"{chunk['source']} "
            f"(chunk {chunk['chunk_index']})"
        )

        if source_label not in sources:
            sources.append(source_label)

    return answer, sources


def main():
    config = Configuration(app_name="local_rag_assistant")
    FoundryLocalManager.initialize(config)

    manager = FoundryLocalManager.instance

    embedding_model = manager.catalog.get_model(
        EMBEDDING_MODEL
    )
    chat_model = manager.catalog.get_model(CHAT_MODEL)

    embedding_model_loaded = False
    chat_model_loaded = False

    try:
        print("Embedding modeli hazırlanıyor...")
        embedding_model.download()
        embedding_model.load()
        embedding_model_loaded = True

        print("Sohbet modeli hazırlanıyor...")
        chat_model.download()
        chat_model.load()
        chat_model_loaded = True

        embedding_client = (
            embedding_model.get_embedding_client()
        )
        chat_client = chat_model.get_chat_client()

        print("\nLocal RAG Assistant hazır.")
        print("Çıkış yapmak için 'exit' yazın.")

        while True:
            question = input("\nSorunuz: ").strip()

            if question.lower() in {"exit", "quit"}:
                print("Uygulama kapatılıyor.")
                break

            if not question:
                print("Lütfen bir soru girin.")
                continue

            start_time = perf_counter()

            answer, sources = answer_query(
                question,
                embedding_client,
                chat_client,
            )

            response_time = perf_counter() - start_time

            print("\n--- GENERATED ANSWER ---")
            print(answer)

            print("\n--- SOURCES ---")

            for source in sources:
                print(f"- {source}")

            print(
                f"\nResponse time: "
                f"{response_time:.2f} seconds"
            )

    finally:
        if chat_model_loaded:
            print("\nSohbet modeli bellekten kaldırılıyor...")
            chat_model.unload()

        if embedding_model_loaded:
            print("Embedding modeli bellekten kaldırılıyor...")
            embedding_model.unload()


if __name__ == "__main__":
    main()