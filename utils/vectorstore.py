import os
import time
from tqdm import tqdm
from langchain_community.vectorstores import Chroma  # Reemplaza import antiguo
from langchain_ollama import OllamaEmbeddings

db_directory = "vectordb"
os.makedirs(db_directory, exist_ok=True)

def crear_vectorstore(documentos_divididos, model_name="deepseek-r1:8b"):
    start_time = time.time()
    embeddings = OllamaEmbeddings(model=model_name, num_thread=4)

    print(f"🔗 Usando modelo de embeddings: {model_name}")
    print(f"💾 Almacenando {len(documentos_divididos)} fragmentos...")

    vectorstore = Chroma.from_documents(
        documents=tqdm(documentos_divididos, desc="📥 Indexando"),
        embedding=embeddings,
        persist_directory=db_directory
    )
    vectorstore.persist()

    print(f"✅ Vectorstore creado en {time.time() - start_time:.2f} s")
    return vectorstore
