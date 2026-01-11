import streamlit as st
import os
import tempfile
from langchain_community.document_loaders import PyPDFLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_openai import ChatOpenAI
from langchain.chains.question_answering import load_qa_chain  # <--- The "Old Faithful" Chain

# Page Config
st.set_page_config(page_title="DevOps RAG Chatbot", layout="wide")
st.title("⚡ Groq-Powered DevOps RAG")
st.markdown("### CI/CD Pipeline Demo (Legacy Mode)")

# Sidebar for Groq API Key
api_key = st.sidebar.text_input("Enter Groq API Key", type="password")
if not api_key:
    api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.warning("Please enter your Groq API Key.")
    st.stop()

# File Upload
uploaded_file = st.file_uploader("Upload your PDF Document", type="pdf")

if uploaded_file is not None:
    with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
        tmp_file.write(uploaded_file.read())
        tmp_file_path = tmp_file.name

    st.success("File uploaded!")

    # 1. EMBEDDINGS
    with st.spinner("Vectorizing..."):
        loader = PyPDFLoader(tmp_file_path)
        documents = loader.load_and_split()
        
        # Create Embeddings
        embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        
        # Create Vector Store
        vectordb = Chroma.from_documents(
            documents, 
            embeddings,
            collection_name="rag_legacy"
        )
        
    st.success("Vector Database Ready!")

    # 2. CHAT (Using load_qa_chain - The robust method)
    question = st.text_input("Ask a question:")

    if question:
        # Define the LLM (Pointing to Groq)
        llm = ChatOpenAI(
            api_key=api_key, 
            base_url="https://api.groq.com/openai/v1",
            model="llama-3.3-70b-versatile",
            temperature=0
        )
        
        # 1. Retrieve relevant documents manually
        retriever = vectordb.as_retriever()
        relevant_docs = retriever.invoke(question)

        # 2. Run the "Stuff" chain with these docs
        # This bypasses the complex 'create_retrieval_chain' logic
        chain = load_qa_chain(llm, chain_type="stuff")
        
        with st.spinner("Thinking..."):
            response = chain.invoke(
                {"input_documents": relevant_docs, "question": question}
            )
            
            st.write("### Answer:")
            st.write(response["output_text"])
            
            with st.expander("See Source Documents"):
                for i, doc in enumerate(relevant_docs):
                    st.write(f"**Source {i+1}:** {doc.page_content[:200]}...")
            
    os.remove(tmp_file_path)