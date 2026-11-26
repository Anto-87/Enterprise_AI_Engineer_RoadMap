
import streamlit as st
import os
import time

from dotenv import load_dotenv

from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings, ChatNVIDIA
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains import create_retrieval_chain
from langchain_core.prompts import ChatPromptTemplate

from langchain_community.vectorstores import FAISS

# Load environment variables
load_dotenv(override=True)

API_KEY = os.getenv("NIVIDIA_API_KEY") or os.getenv("NVIDIA_API_KEY")

if not API_KEY:
    st.error("NVIDIA API key not found. Check your .env file.")
    st.stop()

# Initialize NVIDIA Chat Model
llm = ChatNVIDIA(
    model="nvidia/nemotron-3.5-lightning-30b-a3b",
    api_key=API_KEY,
    temperature=0.5,
    top_p=1,
    max_completion_tokens=1024
)

# Initialize Embeddings and FAISS
def vector_embeddings():

    if "vectors" not in st.session_state:

        with st.spinner("Loading PDF documents and creating embeddings..."):

            embeddings = NVIDIAEmbeddings(
                model="nvidia/nemotron-3.5-embed-8b",
                api_key=API_KEY
            )

            loader = PyPDFDirectoryLoader("./us_census")
            docs = loader.load()

            if not docs:
                st.error("No PDF documents found in ./us_census")
                return

            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=700,
                chunk_overlap=50
            )

            final_documents = text_splitter.split_documents(docs[:30])

            if not final_documents:
                st.error("No document chunks were created.")
                return

            vectors = FAISS.from_documents(
                final_documents,
                embeddings
            )

            st.session_state.vectors = vectors

        st.success("Vector Store DB is ready!")

# Streamlit UI
st.title("NVIDIA NIM - RAG Demo")

# RAG Prompt
rag_prompt = ChatPromptTemplate.from_template("""
Answer the questions based on the provided context only.
If the answer is not available in the context, say you don't know.

<context>
{context}
</context>

Question: {input}

Answer:
""")

# User question
user_question = st.text_input(
    "Enter your questions from documents"
)

# Create document embeddings
if st.button("Document Embedding"):
    vector_embeddings()

# Execute RAG
if user_question:

    if "vectors" not in st.session_state:
        st.warning("Please click Document Embedding first.")
        st.stop()

    document_chain = create_stuff_documents_chain(
        llm,
        rag_prompt
    )

    retriever = st.session_state.vectors.as_retriever(
        search_kwargs={"k": 3}
    )

    retrieval_chain = create_retrieval_chain(
        retriever,
        document_chain
    )

    with st.spinner("Searching documents and generating answer..."):

        start = time.process_time()

        response = retrieval_chain.invoke({
            "input": user_question
        })

        elapsed = time.process_time() - start

    st.write("### Answer")
    st.write(response["answer"])

    st.caption(f"Response time: {elapsed:.2f} seconds")

    # Document Similarity Search
    with st.expander("Document Similarity Search"):

        for i, doc in enumerate(response["context"]):

            st.write(f"**Document Chunk {i+1}**")
            st.write(doc.page_content)
            st.divider()
