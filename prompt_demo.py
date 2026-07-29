from foundry_local_sdk import Configuration, FoundryLocalManager


CONTEXT = """
SQLite is a lightweight, serverless database.
In this project, SQLite is used to store document texts
and their embedding vectors locally.
"""


def ask_question(client, messages):
    response = client.complete_chat(messages)
    return response.choices[0].message.content


def main():
    config = Configuration(app_name="local_rag_assistant")
    FoundryLocalManager.initialize(config)

    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model("qwen2.5-0.5b")

    try:
        print("Model hazırlanıyor...")
        model.download()
        model.load()

        client = model.get_chat_client()

        question = "What is SQLite used for in this project?"

        without_context_messages = [
            {
                "role": "user",
                "content": question,
            }
        ]

        without_context_answer = ask_question(
            client,
            without_context_messages,
        )

        print("\n--- WITHOUT CONTEXT ---")
        print(f"Question: {question}")
        print(f"Answer: {without_context_answer}")

        with_context_messages = [
            {
                "role": "system",
                "content": (
                    "Answer the question using only the provided context. "
                    "If the answer is not found in the context, say: "
                    "'I do not know based on the provided context.'"
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Context:\n{CONTEXT}\n\n"
                    f"Question:\n{question}"
                ),
            },
        ]

        with_context_answer = ask_question(
            client,
            with_context_messages,
        )

        print("\n--- WITH CONTEXT ---")
        print(f"Question: {question}")
        print(f"Answer: {with_context_answer}")

        unknown_question = "Who created the Python programming language?"

        unknown_messages = [
            {
                "role": "system",
                "content": (
                    "Answer the question using only the provided context. "
                    "If the answer is not found in the context, say: "
                    "'I do not know based on the provided context.'"
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Context:\n{CONTEXT}\n\n"
                    f"Question:\n{unknown_question}"
                ),
            },
        ]

        unknown_answer = ask_question(
            client,
            unknown_messages,
        )

        print("\n--- INFORMATION NOT IN CONTEXT ---")
        print(f"Question: {unknown_question}")
        print(f"Answer: {unknown_answer}")

    finally:
        print("\nModel bellekten kaldırılıyor...")
        model.unload()


if __name__ == "__main__":
    main()