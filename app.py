import streamlit as st 
import os
from langchain_community.document_loaders import PDFPlumberLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain.prompts import ChatPromptTemplate
from langchain_ollama import OllamaLLM

template = """
Eres un asistente especializado en procesar y responder preguntas en español. Tu tarea es:
1. analizar el contexto dado en español.
2. Entender la pregunta y responderla en español.
3. Generar una respuesta concisa y clara en español.

Si no encuentras la respuesta a una pregunta, responde con "No tengo información suficiente para responder a esa pregunta". limita tus respuestas a 3 renglones máximo.

Pregunta: {question}
Contenido del documento: {context}
Respuesta en español:
"""

pdfs_directory = "lib/"
db_directory = "vectordb"

os.makedirs(db_directory, exist_ok=True)

embeddings = OllamaEmbeddings(model="deepseek-r1:7b")
vector_store = Chroma(persist_directory=db_directory, embedding_function=embeddings)
model = OllamaLLM(model="deepseek-r1:7b") #temperature=0.1, max_tokens=512)

def upload_pdf(file):
    with open(os.path.join(pdfs_directory, file.name), "wb") as f:
        f.write(file.getbuffer())

def load_pdf(file_path):
    loader = PDFPlumberLoader(file_path)
    documents = loader.load()
    return documents

def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=0, add_start_index=True)
    texts = text_splitter.split_documents(documents)
    return texts

def index_docs(texts):
    vector_store.add_documents(texts)
    vector_store.persist()

def retrieve_docs(query):
    docs = vector_store.similarity_search(query, k=3)
    return docs

def answer_question(question, documents):
    context = "\n\n".join([doc.page_content for doc in documents])
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | model
    return chain.invoke({"question": question, "context": context})

uploaded_file = st.file_uploader("Sube un archivo PDF", type="pdf", accept_multiple_files=False)

if uploaded_file:
    upload_pdf(uploaded_file)
    st.success("Archivo subido exitosamente!")
    documents = load_pdf(os.path.join(pdfs_directory, uploaded_file.name))
    chunked_documents = split_documents(documents)
    index_docs(chunked_documents)
    st.success("Documentos indexados exitosamente!")

    question = st.text_input("Haz una pregunta sobre el documento:")
    if question:
        st.chat_message("user").write(question)
        related_docs = retrieve_docs(question)
        answer = answer_question(question, related_docs)
        st.chat_message("assistant").write(answer)
        st.success("Respuesta generada exitosamente!")




