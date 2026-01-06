# EcoTravel RAG Assistant

### Overview
This project is an AI-powered consultant for eco-tourism. It uses the RAG (Retrieval-Augmented Generation) pattern to provide accurate information based on a custom local dataset.

### Key Components
- **Dataset**: Custom text file with eco-travel rules and hacks for Iceland and Costa Rica.
- **Vector DB**: ChromaDB (Local persistent storage).
- **Embeddings**: Sentence-Transformers (`all-MiniLM-L6-v2`) running locally.
- **LLM**: GPT-4o-mini used for final response generation.
- **Orchestration**: Manual RAG implementation (Search -> Context Injection -> Prompt).

### How to Run
1. `pip install -r requirements.txt`
2. `python ingest.py` (to build the vector database)
3. `streamlit run app.py`

### Video Demonstration
[LINK TO YOUR VIDEO HERE]