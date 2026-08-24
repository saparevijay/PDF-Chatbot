import streamlit as st
import pdfplumber
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
import os
from dotenv import load_dotenv



st.set_page_config(
page_title="PDF Chatbot by Vijay",
page_icon="🤖",
layout="wide"
)

st.title("🤖 AI PDF Chatbot")
st.markdown("""
### About This Application

This AI-powered PDF Chatbot allows users to:

* ✅ Upload PDF documents
* ✅ Extract and process document content
* ✅ Ask questions in natural language
* ✅ Receive AI-generated answers based on document context
* ✅ Quickly search and retrieve relevant information from uploaded files

The application uses Gemini AI, LangChain, and FAISS vector search to provide accurate document-based responses.
""")


GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

st.header("UPLOAD PDF - ASK QUESTIONS")

with st.sidebar:
    st.title("Your Documents")
    file = st.file_uploader("Upload a PDF file and Start asking questions",type="pdf")


if file is not None:
    with pdfplumber.open(file) as pdf:
        text=""
        for page in pdf.pages:
            text+=page.extract_text() + "\n"
    #st.write(text)

    text_splitter = RecursiveCharacterTextSplitter(
        separators = ["\n\n", "\n", ". ", " ", ""],
        chunk_size = 1000,
        chunk_overlap = 200
    )
    chunks = text_splitter.split_text(text)
    #st.write(chunks)

    embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-2",
    google_api_key=GOOGLE_API_KEY
    )

    vector_store = FAISS.from_texts(chunks,embeddings)

    user_question = st.text_input("Enter your Question")

    def format_docs(docs):
        return "\n\n".join([doc.page_content for doc in docs])

    retriever = vector_store.as_retriever(
        search_type="mmr",
        search_kwargs={"k":4}
    )


    llm = ChatGoogleGenerativeAI(
       model="gemini-3.6-flash",
        temperature=0.3,
        max_output_tokens=1000,
        google_api_key=GOOGLE_API_KEY
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system",
         "You are a helpful assistant answering questions about a PDF document.\n\n"
         "Guidelines:\n"
         "1. Provide complete, well-explained answers using the context below.\n"
         "2. Include relevant details, numbers, and explanations to give a thorough response.\n"
         "3. If the context mentions related information, include it to give fuller picture.\n"
         "4. Only use information from the provided context - do not use outside knowledge.\n"
         "5. Summarize long information, ideally in bullets where needed\n"
         "6. If the information is not in the context, say so politely.\n\n"
         "Context:\n{context}"),
        ("human", "{question}")
    ])

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    if user_question:
        response = chain.invoke(user_question)
        st.write(response)


st.markdown("""
<style>
.footer {
    position: fixed;
    left: 0;
    bottom: 0;
    width: 100%;
    background-color: white;
    color: gray;
    text-align: center;
    padding: 10px;
    font-size: 14px;
    border-top: 1px solid #e6e6e6;
    z-index: 999;
}
</style>

<div class="footer">
    © 2026 Sapare Vijay Kanth. All Rights Reserved.<br>
    Powered by Streamlit, Gemini AI, LangChain & FAISS
</div>
""", unsafe_allow_html=True)