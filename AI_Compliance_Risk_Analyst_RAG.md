# AI Compliance Risk Analyst (RAG-based System)

## 1. Main Idea
AI Compliance Risk Analyst is a Retrieval-Augmented Generation (RAG) system designed to assist compliance officers, auditors, and risk analysts in analyzing internal corporate policies, regulatory requirements, and procedural documents.

The system retrieves relevant policy fragments and provides grounded, explainable answers to compliance-related questions using Large Language Models enhanced by vector search.

## 2. Key Concepts
- Retrieval-Augmented Generation (RAG)
- Vector embeddings and semantic search
- Compliance and risk analysis
- Explainable AI responses
- Human-in-the-loop decision support

## 3. Design Overview
The system follows a classical RAG pipeline:
1. User submits a compliance-related question
2. The question is converted into an embedding vector
3. A vector database retrieves the most relevant policy documents
4. Retrieved documents are injected into the LLM prompt
5. The LLM generates a grounded and explainable response

## 4. Dataset Concept
The dataset represents internal compliance knowledge and includes:
- Corporate policies (e.g., Data Protection, Access Control)
- Risk scenarios and interpretations
- Regulatory excerpts (simplified)
- Policy violation examples

Each document is:
- Chunked into semantically meaningful sections
- Annotated with metadata (category, source, risk domain)

## 5. System Technical Details
- Language: Python 3.10+
- Embeddings: OpenAI text-embedding-3-small
- Vector Database: ChromaDB (local)
- LLM Provider: OpenAI (GPT-4 / GPT-4o-mini)
- UI: Streamlit Web App
- OS: Windows + WSL / Docker

## 6. Architecture Components
- Data ingestion and chunking pipeline
- Embedding generation client
- Vector database with similarity search
- RAG orchestration logic
- User interface

## 7. Functional Requirements
- Semantic search over compliance documents
- Grounded LLM answers using retrieved context
- Display of cited policy fragments
- Local database execution

## 8. Non-Functional Requirements
- Low latency for retrieval
- Explainable responses
- Secure API key handling
- Modular and extendable architecture

## 9. Limitations
- The system does not replace legal or compliance experts
- Dataset is limited and demonstrational
- Responses depend on embedding quality and chunking strategy

## 10. Demo Video
[LINK_TO_VIDEO]
