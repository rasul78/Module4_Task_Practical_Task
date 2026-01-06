import streamlit as st
import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage

st.set_page_config(page_title="EcoTravel AI", page_icon="🌿")
st.title("🌿 EcoTravel RAG Assistant")

GROQ_API_KEY = ""
DB_DIR = os.path.join(os.getcwd(), "chroma_db")

@st.cache_resource
def load_rag_system():
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    
    if not os.path.exists(DB_DIR):
        st.error("❌ Database not found! Please run ingest.py first.")
        st.stop()
    
    vector_db = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)
    
    llm = ChatGroq(
        groq_api_key=GROQ_API_KEY,
        model_name="llama-3.3-70b-versatile",
        temperature=0.1
    )
    return vector_db, llm

try:
    vector_db, llm = load_rag_system()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if query := st.chat_input("Ask about sustainable travel..."):
        st.session_state.messages.append({"role": "user", "content": query})
        with st.chat_message("user"):
            st.markdown(query)

        with st.chat_message("assistant"):
            search_results = vector_db.similarity_search(query, k=2)
            context = "\n\n".join([doc.page_content for doc in search_results])
            
            messages = [
                SystemMessage(content=f"Use the following context to answer the user's question. Context: {context}"),
                HumanMessage(content=query)
            ]
            
            response = llm.invoke(messages)
            
            source = search_results[0].metadata.get('source', 'travel_data.txt')
            full_response = f"{response.content}\n\n**Source:** `{source}`"
            
            st.markdown(full_response)
            st.session_state.messages.append({"role": "assistant", "content": full_response})

except Exception as e:
    st.error(f"⚠️ System Error: {e}")