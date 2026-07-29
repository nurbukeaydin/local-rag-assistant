from foundry_local_sdk import Configuration, FoundryLocalManager


def main():
    print("Foundry Local SDK başlatılıyor...")

    config = Configuration(app_name="local_rag_assistant")
    FoundryLocalManager.initialize(config)

    manager = FoundryLocalManager.instance

    print("Model hazırlanıyor...")

    model = manager.catalog.get_model("qwen2.5-0.5b")

    try:
        print("Model indiriliyor...")
        model.download()

        print("Model belleğe yükleniyor...")
        model.load()

        client = model.get_chat_client()

        messages = [
            {
                "role": "user",
                "content": "Hello! Introduce yourself in one short sentence.",
            }
        ]

        print("\nModele mesaj gönderiliyor...\n")

        response = client.complete_chat(messages)

        answer = response.choices[0].message.content
        print("Model response:")
        print(answer)

    finally:
        print("\nModel bellekten kaldırılıyor...")
        model.unload()


if __name__ == "__main__":
    main()