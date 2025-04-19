
# Importaciones
import os
import requests
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain.vectorstores import Chroma
from langchain.chains import RetrievalQA

# Configuración de la carpeta para la base de datos vectorial
db_directory = "vectordb"
os.makedirs(db_directory, exist_ok=True)

# Parte 1: Carga de documentos PDF
# Ejemplo del notebook - Descargar PDFs de URLs
urls = [
    'https://arxiv.org/pdf/2306.06031v1.pdf',
    'https://arxiv.org/pdf/2306.12156v1.pdf',
    'https://arxiv.org/pdf/2306.14289v1.pdf',
    'https://arxiv.org/pdf/2305.10973v1.pdf',
    'https://arxiv.org/pdf/2306.13643v1.pdf'
]

ml_papers = []

for i, url in enumerate(urls):
    response = requests.get(url)
    filename = f'paper{i+1}.pdf'
    with open(filename, 'wb') as f:
        f.write(response.content)
        print(f'Descargado {filename}')

        loader = PyPDFLoader(filename)
        data = loader.load()
        ml_papers.extend(data)

print('Contenido de ml_papers:')
print(f"Total de documentos cargados: {len(ml_papers)}")

# Parte 2: Dividir documentos en fragmentos más pequeños
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1500,
    chunk_overlap=200,
    length_function=len
)

documents = text_splitter.split_documents(ml_papers)
print(f"Total de fragmentos después de la división: {len(documents)}")

# Parte 3: Crear embeddings y base de datos vectorial usando Ollama
embeddings = OllamaEmbeddings(model="deepseek-r1:8b")

vectorstore = Chroma.from_documents(
    documents=documents,
    embedding=embeddings,
    persist_directory=db_directory
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)

# Parte 4: Configurar el modelo de lenguaje DeepSeek a través de Ollama
llm = OllamaLLM(
    model="deepseek-r1:8b",
    temperature=0.1
)

# Parte 5: Crear la cadena de preguntas y respuestas
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever
)

# Parte 6: Ejemplos de consultas
# Ejemplo 1
query = "Cual es el tema principal del texto?"
print(f"\nPregunta: {query}")
respuesta = qa_chain.run(query)
print(f"Respuesta: {respuesta}")


# Función para hacer consultas interactivas
def hacer_consulta():
    while True:
        query = input("\nIngresa tu pregunta (o 'salir' para terminar): ")
        if query.lower() == 'salir':
            break
        
        respuesta = qa_chain.run(query)
        print(f"Respuesta: {respuesta}")

# Descomentar para usar la función interactiva
# hacer_consulta('Cual es el tema principal del texto?')