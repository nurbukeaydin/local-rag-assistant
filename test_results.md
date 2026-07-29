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
| T09 | Edge Case | Tell me about technology. | The application should handle the general question without crashing and remain grounded in retrieved context. | No chunk passed the 0.55 similarity threshold, so the system returned the fallback response without calling the chat model. | None | 0.12 s | Pass | Initial response took 6.41 s and was overly long. After threshold optimization, the response became concise and significantly faster. |

## Identified Issues

1. Retrieval originally returned three chunks even when all similarity scores were low. Resolved with a similarity threshold.
2. A general question originally produced an overly long answer. Resolved by returning an early fallback for weak retrieval results.
3. Some valid locally generated answers take approximately four seconds. This remains acceptable for the selected local model and hardware.
4. Lower-ranked chunks may be loosely related, but only chunks passing the threshold are now used as context.

## Planned Improvements

1. Add a minimum similarity threshold so weak retrieval results are not treated as reliable context.
2. Return the fallback response before calling the chat model when no chunk passes the threshold.
3. Strengthen the system prompt so answers remain concise.
4. Continue using three chunks for well-matched queries, but avoid passing unrelated chunks to the model.

## Improvement Verification

A minimum similarity threshold of `0.55` was added to prevent weak retrieval results from being used as reliable context.

### Results

- The France capital query initially took 1.24 seconds. After the threshold was added, it returned the fallback response in 0.16 seconds without calling the chat model.
- The general technology query initially took 6.41 seconds and produced an overly long answer. After the threshold was added, it returned the fallback response in 0.12 seconds.
- The RAG pipeline question still retrieved the correct chunks and generated the correct answer, confirming that the threshold did not block valid queries.
- Low-confidence queries now return no misleading source citations.

## Implemented Improvements

1. Added a minimum similarity threshold of `0.55`.
2. Added an early fallback response when no retrieved chunk passes the threshold.
3. Prevented unnecessary chat-model calls for low-confidence queries.
4. Prevented low-relevance chunks from appearing as answer sources.
5. Reduced response time for unanswerable and overly general queries.