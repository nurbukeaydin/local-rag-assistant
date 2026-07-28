# Local RAG AI Assistant with Microsoft Foundry Local

A fully local document question-answering assistant built with Python, SQLite, embeddings, Retrieval-Augmented Generation (RAG), and Microsoft Foundry Local.

## Project Goal

The goal of this project is to build an offline question-answering assistant that:

- Stores local documents and their embeddings
- Retrieves relevant document sections using vector similarity
- Adds the retrieved information to the model prompt
- Generates source-grounded answers with a local language model
- Works without sending private documents to a cloud service

## Technologies

- Python 3.13
- Microsoft Foundry Local
- SQLite
- Text Embeddings
- Cosine Similarity
- Retrieval-Augmented Generation
- Visual Studio Code
- Git

## Project Architecture

```text
User Question
      ↓
Question Embedding
      ↓
Vector Similarity Search
      ↓
Relevant Document Chunks
      ↓
Augmented Prompt
      ↓
Foundry Local LLM
      ↓
Source-Grounded Answer
```

## Project Structure

```text
local-rag-assistant/
├── data/
├── database/
├── exercises/
├── internship_notes/
├── src/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```