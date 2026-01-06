import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


DB_DIR = os.path.join(os.getcwd(), "chroma_db")
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vector_db = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)


eval_set = [
    ("How to save water?", "water"),
    ("Iceland energy", "geothermal"),
    ("Packing tips", "plastic"),
    ("Costa Rica transport", "carbon"),
    ("Electric campers", "zero-emission")
]

def run_evaluation(k_value):
    success_count = 0
    for query, keyword in eval_set:
        
        results = vector_db.similarity_search(query, k=k_value)
        
       
        found = any(keyword.lower() in res.page_content.lower() for res in results)
        if found:
            success_count += 1
            
    return success_count / len(eval_set)

print("--- RAG Advanced Metrics Evaluation ---")

baseline_score = run_evaluation(k_value=1) 
print(f"Baseline Retrieval Rate (k=1): {baseline_score:.2%}")


improved_score = run_evaluation(k_value=3) 
print(f"Improved Retrieval Rate (k=3): {improved_score:.2%}")


improvement = ((improved_score - baseline_score) / (baseline_score if baseline_score > 0 else 1)) * 100
print(f"Total Quality Improvement: {improvement:.2f}%")