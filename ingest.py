import json
import sqlite3
from pathlib import Path

from foundry_local_sdk import Configuration, FoundryLocalManager


DATA_DIRECTORY = Path("data")
DATABASE_PATH = Path("rag.db")
EMBEDDING_MODEL = "qwen3-embedding-0.6b"


def split_document(document_text):
    """Split a document into paragraph-based chunks."""
    return [
        paragraph.strip()
        for paragraph in document_text.split("\n\n")
        if paragraph.strip()
    ]


def read_documents():
    """Read all text files and return their paragraph chunks."""
    chunk_records = []

    document_paths = sorted(DATA_DIRECTORY.glob("*.txt"))

    for document_path in document_paths:
        document_text = document_path.read_text(encoding="utf-8")
        chunks = split_document(document_text)

        print(
            f"{document_path.name}: "
            f"{len(chunks)} chunk oluşturuldu."
        )

        for chunk_index, chunk in enumerate(chunks, start=1):
            chunk_records.append(
                {
                    "source": document_path.name,
                    "chunk_index": chunk_index,
                    "content": chunk,
                }
            )

    return document_paths, chunk_records


def create_database(connection):
    """Create the SQLite table used by the knowledge base."""
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS document_chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT NOT NULL,
            chunk_index INTEGER NOT NULL,
            content TEXT NOT NULL,
            embedding TEXT NOT NULL
        )
        """
    )

    # Ingestion can safely be run again after documents change.
    cursor.execute("DELETE FROM document_chunks")

    connection.commit()


def save_chunks(connection, chunk_records, embeddings):
    """Store chunk text and embedding vectors in SQLite."""
    cursor = connection.cursor()

    rows = []

    for chunk_record, embedding in zip(
        chunk_records,
        embeddings,
    ):
        rows.append(
            (
                chunk_record["source"],
                chunk_record["chunk_index"],
                chunk_record["content"],
                json.dumps(embedding),
            )
        )

    cursor.executemany(
        """
        INSERT INTO document_chunks (
            source,
            chunk_index,
            content,
            embedding
        )
        VALUES (?, ?, ?, ?)
        """,
        rows,
    )

    connection.commit()


def verify_database(connection):
    """Verify how many chunks were stored."""
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM document_chunks
        """
    )

    chunk_count = cursor.fetchone()[0]

    print(f"\nSQLite'a kaydedilen chunk sayısı: {chunk_count}")

    cursor.execute(
        """
        SELECT id, source, chunk_index
        FROM document_chunks
        ORDER BY id
        """
    )

    print("\nKaydedilen kayıtlar:")

    for document_id, source, chunk_index in cursor.fetchall():
        print(
            f"ID {document_id}: "
            f"{source} - Chunk {chunk_index}"
        )


def main():
    document_paths, chunk_records = read_documents()

    if not document_paths:
        print("data klasöründe hiçbir .txt dosyası bulunamadı.")
        return

    if not chunk_records:
        print("Dokümanlardan hiçbir chunk oluşturulamadı.")
        return

    print(f"\nToplam doküman sayısı: {len(document_paths)}")
    print(f"Toplam chunk sayısı: {len(chunk_records)}")

    config = Configuration(app_name="local_rag_assistant")
    FoundryLocalManager.initialize(config)

    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(EMBEDDING_MODEL)

    model_loaded = False

    try:
        print("\nEmbedding modeli hazırlanıyor...")
        model.download()

        print("Embedding modeli belleğe yükleniyor...")
        model.load()
        model_loaded = True

        embedding_client = model.get_embedding_client()

        chunk_texts = [
            chunk_record["content"]
            for chunk_record in chunk_records
        ]

        print("Chunk embedding'leri oluşturuluyor...")

        embedding_response = (
            embedding_client.generate_embeddings(chunk_texts)
        )

        embeddings = [
            item.embedding
            for item in embedding_response.data
        ]

        print(f"Üretilen embedding sayısı: {len(embeddings)}")

        with sqlite3.connect(DATABASE_PATH) as connection:
            create_database(connection)
            save_chunks(
                connection,
                chunk_records,
                embeddings,
            )
            verify_database(connection)

        print("\nIngestion başarıyla tamamlandı.")

    finally:
        if model_loaded:
            print("\nEmbedding modeli bellekten kaldırılıyor...")
            model.unload()


if __name__ == "__main__":
    main()