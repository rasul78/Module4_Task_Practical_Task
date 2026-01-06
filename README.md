# 🌿 EcoTravel RAG: Smart Green Assistant

This is a Retrieval-Augmented Generation (RAG) system designed to help travelers find eco-friendly tips and rules for destinations like Iceland and Costa Rica.

## 🛠 Tech Stack
- **UI**: Streamlit
- **Orchestration**: Manual RAG Pattern (Context Injection)
- **Vector Database**: ChromaDB (Local)
- **Embeddings**: `sentence-transformers/all-MiniLM-L6-v2` (HuggingFace)
- **LLM**: Groq 

## 🚀 How to Use
1. Install dependencies: `pip install -r requirements.txt`
2. Prepare the database: `python ingest.py`
3. Run the app: `streamlit run app.py`

## 📊 Dataset
The dataset consists of curated text files in the `/data` folder containing specific eco-travel regulations and sustainable lifehacks.