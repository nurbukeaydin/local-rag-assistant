import json
import sqlite3


DATABASE_NAME = "documents.db"


def create_database(connection):
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            embedding TEXT
        )
        """
    )

    connection.commit()


def insert_documents(connection):
    cursor = connection.cursor()

    documents = [
        (
            "Python is a programming language.",
            json.dumps([0.12, 0.25, 0.38]),
        ),
        (
            "SQLite is a lightweight local database.",
            json.dumps([0.42, 0.18, 0.73]),
        ),
        (
            "RAG retrieves relevant information from documents.",
            json.dumps([0.67, 0.51, 0.29]),
        ),
    ]

    cursor.executemany(
        """
        INSERT INTO documents (content, embedding)
        VALUES (?, ?)
        """,
        documents,
    )

    connection.commit()


def show_all_documents(connection):
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, content, embedding
        FROM documents
        """
    )

    rows = cursor.fetchall()

    print("\nAll documents:")

    for row in rows:
        document_id, content, embedding_text = row
        embedding = json.loads(embedding_text)

        print(f"\nID: {document_id}")
        print(f"Content: {content}")
        print(f"Embedding: {embedding}")


def search_documents(connection, keyword):
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, content
        FROM documents
        WHERE content LIKE ?
        """,
        (f"%{keyword}%",),
    )

    rows = cursor.fetchall()

    print(f"\nSearch results for '{keyword}':")

    for document_id, content in rows:
        print(f"{document_id}: {content}")


def main():
    connection = sqlite3.connect(DATABASE_NAME)

    try:
        create_database(connection)
        insert_documents(connection)
        show_all_documents(connection)
        search_documents(connection, "SQLite")

    finally:
        connection.close()
        print("\nDatabase connection closed.")


if __name__ == "__main__":
    main()