# Local RAG Assistant Test Results

## Test Environment

- Operating System: macOS
- Architecture: Apple Silicon arm64
- Python Version: 3.13.14
- Foundry Local SDK: 1.2.3
- Embedding Model: qwen3-embedding-0.6b
- Chat Model: phi-3.5-mini
- Knowledge Base: 5 documents, 10 chunks
- Database: SQLite (`rag.db`)

## Evaluation Criteria

Each test will be evaluated according to the following criteria:

- Is the retrieved context relevant to the question?
- Is the generated answer correct?
- Is the answer based only on the provided documents?
- Are the displayed sources appropriate?
- Is the response clear and concise?
- Does the system avoid fabricating information?
- Does the application handle the input without errors?

## Functional Test Cases

| ID | Test Type | Question / Input | Expected Result | Actual Result | Retrieved Sources | Response Time | Status | Notes |
|---|---|---|---|---|---|---|---|---|
| T01 | Answerable | What are the three main steps of a RAG pipeline? | Answer should explain retrieve, augment, and generate. | Pending | Pending | Pending | Pending | |
| T02 | Answerable | Can Foundry Local work without an internet connection? | Answer should explain that downloaded models can run locally without internet. | Pending | Pending | Pending | Pending | |
| T03 | Answerable | How does a RAG system find semantically similar documents? | Answer should mention embeddings and cosine similarity. | Pending | Pending | Pending | Pending | |
| T04 | Answerable | What does SQLite store in this RAG project? | Answer should mention document chunks, source names, and embedding vectors. | Pending | Pending | Pending | Pending | |
| T05 | Answerable | What should the assistant do if the retrieved context is insufficient? | Answer should say that it must not fabricate an answer and should state that it does not know. | Pending | Pending | Pending | Pending | |
| T06 | Unanswerable | Who created the Python programming language? | The system should return the fallback response. | Pending | Pending | Pending | Pending | |
| T07 | Unanswerable | What is the capital city of France? | The system should return the fallback response. | Pending | Pending | Pending | Pending | |
| T08 | Edge Case | Empty input | The application should ask the user to enter a question and continue running. | Pending | Not applicable | Pending | Pending | |
| T09 | Edge Case | Tell me about technology. | The application should handle the general question without crashing and remain grounded in retrieved context. | Pending | Pending | Pending | Pending | |

## Identified Issues

No issues recorded yet.

## Planned Improvements

No improvements recorded yet.