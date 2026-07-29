# Local RAG AI Assistant with Microsoft Foundry Local

A fully local document question-answering assistant built with Python, SQLite, text embeddings, Retrieval-Augmented Generation (RAG), and Microsoft Foundry Local.

The application searches a local knowledge base, retrieves relevant document sections, and generates source-grounded answers with an on-device language model.

## Project Goal

This project aims to build an offline assistant that:

- Reads local text documents
- Splits documents into smaller chunks
- Generates embedding vectors
- Stores chunks and embeddings in SQLite
- Retrieves relevant information using cosine similarity
- Generates answers based only on the retrieved context
- Displays the sources used in each answer
- Avoids fabricating answers when information is unavailable

After the required models are downloaded, the application can continue working locally without sending document content to a cloud service.

## Main Features

- Local document processing
- SQLite-backed knowledge base
- Paragraph-based chunking
- Local embedding generation
- Cosine similarity search
- Top-K document retrieval
- Minimum similarity threshold
- Source-grounded answers
- Safe fallback for unsupported questions
- Source citation in terminal output
- Response-time measurement
- Interactive command-line interface

## Technologies

- Python 3.13
- Microsoft Foundry Local
- Foundry Local Python SDK
- SQLite
- Text Embeddings
- Cosine Similarity
- Retrieval-Augmented Generation
- Git

## Models

```text
Embedding Model: qwen3-embedding-0.6b
Chat Model: phi-3.5-mini
```

## RAG Architecture

```text
Local Documents
      ↓
Document Chunking
      ↓
Embedding Generation
      ↓
SQLite Knowledge Base
      ↓
User Question
      ↓
Question Embedding
      ↓
Cosine Similarity Search
      ↓
Relevant Chunks
      ↓
Similarity Threshold
      ↓
Foundry Local LLM
      ↓
Source-Grounded Answer
```

## Knowledge Base

The current knowledge base contains five short documents:

```text
data/
├── embeddings.txt
├── foundry_local.txt
├── prompt_engineering.txt
├── rag.txt
└── sqlite.txt
```

These documents currently produce:

```text
5 documents
10 chunks
10 embedding vectors
```

## Project Structure

```text
local-rag-assistant/
├── data/
├── embedding_demo.py
├── hello_model.py
├── ingest.py
├── main.py
├── prompt_demo.py
├── retrieval.py
├── sqlite_demo.py
├── rag.db
├── test_results.md
├── requirements.txt
├── README.md
└── .gitignore
```

## Main Files

- `ingest.py`: Reads documents, creates chunks and embeddings, and stores them in SQLite.
- `retrieval.py`: Embeds user queries and retrieves the most similar document chunks.
- `main.py`: Runs the complete interactive RAG assistant.
- `test_results.md`: Contains functional tests, edge cases, response times, and improvements.
- `embedding_demo.py`, `sqlite_demo.py`, `prompt_demo.py`: Foundational Phase 1 exercises.

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd local-rag-assistant
```

### 2. Create a virtual environment

```bash
python3.13 -m venv .venv
```

### 3. Activate the environment

macOS or Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Verify Foundry Local

```bash
foundry --version
```

## Build the Knowledge Base

Run the ingestion pipeline:

```bash
python ingest.py
```

Expected summary:

```text
Toplam doküman sayısı: 5
Toplam chunk sayısı: 10
Üretilen embedding sayısı: 10
SQLite'a kaydedilen chunk sayısı: 10
Ingestion başarıyla tamamlandı.
```

Run ingestion again whenever documents are added or changed.

## Test Retrieval

```bash
python retrieval.py
```

The script generates an embedding for a sample query and displays the most relevant chunks with their similarity scores.

## Run the Assistant

```bash
python main.py
```

Example question:

```text
What are the three main steps of a RAG pipeline?
```

Close the application with:

```text
exit
```

## Similarity Threshold

The application uses a minimum similarity threshold of:

```text
0.55
```

If no retrieved chunk reaches this score, the chat model is not called. The application returns:

```text
I do not know based on the provided context.
```

This prevents weak retrieval results from producing misleading answers and improves response time.

## Example Queries

Questions covered by the knowledge base:

```text
What are the three main steps of a RAG pipeline?
Can Foundry Local work without an internet connection?
How does a RAG system find semantically similar documents?
What does SQLite store in this RAG project?
```

Questions intentionally not covered:

```text
Who created the Python programming language?
What is the capital city of France?
```

Unsupported questions return the fallback response without using outside knowledge.

## Testing

The application was tested with:

- Answerable questions
- Unsupported questions
- Empty input
- General questions
- Source verification
- Retrieval relevance
- Response-time measurement
- Hallucination prevention

All nine functional and edge-case tests passed.

Detailed results are available in [`test_results.md`](test_results.md).

## Improvements After Testing

Testing resulted in the following improvements:

- Added a `0.55` similarity threshold
- Added an early fallback for low-confidence queries
- Prevented unnecessary chat-model calls
- Prevented weak chunks from appearing as answer sources
- Added response-time measurement
- Added embedding-dimension validation
- Added chunk and embedding count validation
- Added SQLite record-count verification

## Limitations

- Only plain-text `.txt` documents are supported.
- The current knowledge base is small.
- Chunking is paragraph-based rather than token-based.
- Similarity search is performed directly in Python.
- The threshold is tuned for the current sample dataset.
- The application currently uses a command-line interface.
- Multi-turn conversation history is not stored.

## Future Improvements

- Add PDF, Markdown, and Word document support
- Add token-based chunking with overlap
- Create a Streamlit or web interface
- Add automated tests
- Store conversation history
- Support larger knowledge bases with a vector database
- Add configurable retrieval settings
- Add multilingual document support

## Privacy

Document processing, embedding generation, retrieval, and answer generation are performed locally.

The application does not intentionally send document contents or user questions to an external cloud API.

## Project Status

The project includes:

- Foundational Foundry Local exercises
- Document ingestion pipeline
- SQLite knowledge base
- Semantic retrieval pipeline
- Local language model integration
- Interactive CLI
- Functional and edge-case testing
- Performance improvements
- Final code cleanup and documentation

The application is ready for demonstration.