# Importaciones
import os
import glob
import time
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain.vectorstores import Chroma
from langchain.chains import RetrievalQA

# Configuración de carpetas
upload_directory = "uploads"
db_directory = "vectordb"

# Crear directorios si no existen
os.makedirs(upload_directory, exist_ok=True)
os.makedirs(db_directory, exist_ok=True)

# Parte 1: Cargar documentos PDF desde la carpeta uploads
def cargar_documentos_locales(max_pages=None):
    """
    Carga los documentos PDF de la carpeta uploads.
    :param max_pages: Limita el número de páginas por documento (None para cargar todas)
    """
    documentos = []
    archivos_pdf = glob.glob(os.path.join(upload_directory, "*.pdf"))
    
    if not archivos_pdf:
        print(f"No se encontraron archivos PDF en la carpeta {upload_directory}")
        return documentos
    
    for archivo in archivos_pdf:
        try:
            print(f"Cargando {archivo}...")
            loader = PyPDFLoader(archivo)
            if max_pages:
                # Cargar solo las primeras max_pages páginas
                data = loader.load()[:max_pages]
            else:
                data = loader.load()
            documentos.extend(data)
            print(f"  → Cargado exitosamente: {len(data)} páginas")
        except Exception as e:
            print(f"  → Error al cargar {archivo}: {str(e)}")
    
    print(f"Total de documentos cargados: {len(documentos)}")
    return documentos

# Parte 2: Dividir documentos con parámetros optimizados
def dividir_documentos(documentos, chunk_size=2000, chunk_overlap=100):
    """
    Divide los documentos en fragmentos más pequeños.
    :param documentos: Lista de documentos a dividir
    :param chunk_size: Tamaño de cada fragmento
    :param chunk_overlap: Superposición entre fragmentos
    """
    start_time = time.time()
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len
    )

    documentos_divididos = text_splitter.split_documents(documentos)
    
    print(f"Tiempo de división: {time.time() - start_time:.2f} segundos")
    print(f"Total de fragmentos: {len(documentos_divididos)}")
    
    return documentos_divididos

# Parte 3: Crear embeddings con parámetros optimizados
def crear_vectorstore(documentos_divididos, model_name="deepseek-r1:7b"):
    """
    Crea embeddings y almacena en una base de datos vectorial.
    :param documentos_divididos: Fragmentos de documentos a procesar
    :param model_name: Nombre del modelo a utilizar para embeddings
    """
    start_time = time.time()
    
    embeddings = OllamaEmbeddings(
        model=model_name,
        num_thread=4  # Paralelizar el proceso
    )
    
    print(f"Usando modelo de embeddings: {model_name}")
    print("Creando vectorstore...")
    
    # Procesar en lotes más pequeños si hay muchos documentos
    batch_size = 5
    total_docs = len(documentos_divididos)
    
    if total_docs > batch_size:
        print(f"Procesando {total_docs} documentos en lotes de {batch_size}...")
        
        # Crear vectorstore inicial con el primer lote
        vectorstore = Chroma.from_documents(
            documents=documentos_divididos[:batch_size],
            embedding=embeddings,
            persist_directory=db_directory
        )
        vectorstore.persist()
        
        # Añadir el resto de los lotes
        for i in range(batch_size, total_docs, batch_size):
            batch_end = min(i + batch_size, total_docs)
            print(f"Procesando lote {i//batch_size + 1}: documentos {i} a {batch_end-1}")
            
            vectorstore.add_documents(documentos_divididos[i:batch_end])
            vectorstore.persist()
    else:
        # Procesar todos los documentos a la vez si hay pocos
        vectorstore = Chroma.from_documents(
            documents=documentos_divididos,
            embedding=embeddings,
            persist_directory=db_directory
        )
        vectorstore.persist()
    
    print(f"Tiempo de creación de vectorstore: {time.time() - start_time:.2f} segundos")
    return vectorstore

# Función principal para procesar y consultar
def procesar_y_consultar(
    max_pages=None, 
    chunk_size=2000, 
    chunk_overlap=100, 
    embedding_model="deepseek-r1:7b",
    llm_model="deepseek-r1:7b"
):
    """
    Procesa documentos y configura el sistema de consultas.
    """
    # Cargar documentos (limitados si es necesario)
    documentos = cargar_documentos_locales(max_pages)
    
    if not documentos:
        return None
    
    # Dividir documentos
    documentos_divididos = dividir_documentos(documentos, chunk_size, chunk_overlap)
    
    # Crear vectorstore
    vectorstore = crear_vectorstore(documentos_divididos, embedding_model)
    
    # Configurar retriever
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    
    # Configurar LLM
    print(f"Configurando LLM: {llm_model}")
    llm = OllamaLLM(
        model=llm_model,
        temperature=0.1
    )
    
    # Crear cadena QA
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever
    )
    
    print("Sistema listo para consultas")
    return qa_chain

# Función para hacer consultas interactivas
def hacer_consulta(qa_chain):
    """
    Inicia una sesión interactiva de consultas.
    """
    if not qa_chain:
        print("No se pudo inicializar el sistema de consultas.")
        return
    
    print("\n=== Sistema listo para responder preguntas ===")
    
    while True:
        query = input("\nIngresa tu pregunta (o 'salir' para terminar): ")
        if query.lower() in ['salir', 'exit', 'quit']:
            break
        
        try:
            start_time = time.time()
            respuesta = qa_chain.run(query)
            tiempo_respuesta = time.time() - start_time
            
            print(f"\nRespuesta: {respuesta}")
            print(f"Tiempo de respuesta: {tiempo_respuesta:.2f} segundos\n")
        except Exception as e:
            print(f"\nError al procesar la consulta: {str(e)}\n")

# Ejecutar el proceso con parámetros optimizados
if __name__ == "__main__":
    # Parámetros optimizados
    qa_chain = procesar_y_consultar(
        max_pages=100,            # Limitar a 30 páginas por documento
        chunk_size=2000,         # Chunks más grandes
        chunk_overlap=100,       # Menos overlap
        embedding_model="deepseek-r1:7b",  # Modelo de 7B para embeddings
        llm_model="deepseek-r1:7b"         # Modelo de 7B para respuestas
    )
    
    hacer_consulta(qa_chain)