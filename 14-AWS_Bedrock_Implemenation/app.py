import json
import os 
import sys
import boto3
import streamlit as st

## We wil be using titan embedding model to generate embeddings

from langchain_aws import BedrockEmbeddings, ChatBedrock, Bedrock,ChatBedrockConverse

## Data Ingestion 

import numpy as np 
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFDirectoryLoader


# Vector embeddings and vector store 

from langchain_community.vectorstores import FAISS

# LLm Models 
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA

# Bedrock client 
bedrock = boto3.client(
    service_name='bedrock-runtime',
    region_name='ap-southeast-2',
)
bedrock_embeddings = BedrockEmbeddings(model_id="amazon.titan-embed-text-v2:0",
                                       client=bedrock)

## Data Ingestion 
def data_ingestion():
    loader = PyPDFDirectoryLoader(
      'data'
    )
    documents = loader.load()

    text_splitter=RecursiveCharacterTextSplitter(chunk_size=10000,chunk_overlap=1000)
    final_documents=text_splitter.split_documents(documents)
    return final_documents

## Vector Embeddings and Vector Store
def get_vector_store(docs):
    vectors=FAISS.from_documents(docs,bedrock_embeddings)
    vectors.save_local("faiss_index")


def get_nova_llm():
    llm = ChatBedrockConverse(
        model="global.amazon.nova-2-lite-v1:0",
        client=bedrock,
        region_name="ap-southeast-2",
        max_tokens=512,
        temperature=0.5
    )
    return llm

def get_nova_llm_():
    ## Create the Anthropic Claude LLM
    llm = Bedrock(
       model_id = "amazon.nova-2-lite-v1:0",
        client=bedrock,
        model_kwargs={'maxTokens':512}
    )
    return llm


prompt_template = """
Use the following context to answer the question.

Provide a concise but detailed answer.
If you don't know the answer, say that you don't know.
Do not make up information.

Context:
{context}

Question:
{question}

Answer:
"""

PROMPT = PromptTemplate(
    template=prompt_template,
    input_variables=["context", "question"]
)

def get_response_llm(llm, faiss_index, query):

    qa = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=faiss_index.as_retriever(
            search_kwargs={"k": 3}
        ),
        chain_type_kwargs={
            "prompt": PROMPT
        }
    )

    answer = qa.invoke({"query": query})

    return answer["result"]


def main():
    st.set_page_config("Chat PDF")
    
    st.header("Chat with PDF using AWS Bedrock")

    user_question = st.text_input("Ask a Question from the PDF Files")

    with st.sidebar:
        st.title("Update Or Create Vector Store:")
        
        if st.button("Vectors Update"):
            with st.spinner("Processing..."):
                docs = data_ingestion()
                get_vector_store(docs)
                st.success("Done")

    if st.button("Nova Output"):
        with st.spinner("Processing..."):
            faiss_index = FAISS.load_local("faiss_index", bedrock_embeddings, allow_dangerous_deserialization=True)
            llm=get_nova_llm()
            
            #faiss_index = get_vector_store(docs)
            st.write(get_response_llm(llm,faiss_index,user_question))
            st.success("Done")

if __name__ == "__main__":
    main()