import os
from langchain_community.document_loaders import TextLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma

def build_vector_db():
    
    loader = TextLoader("./data/ecology_travel.txt", encoding='utf-8')
 
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=50)
    texts = text_splitter.split_documents(loader.load())
   
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    Chroma.from_documents(texts, embeddings, persist_directory="./chroma_db")
    print(" Database is created in folder chroma_db!")

if __name__ == "__main__":
    build_vector_db()