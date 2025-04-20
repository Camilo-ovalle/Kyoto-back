from utils.loader import cargar_documentos_locales
from utils.textCleaning import limpiar_texto
from utils.splitters import dividir_por_oraciones
from utils.vectorstore import crear_vectorstore

from langchain.chains import RetrievalQA
from langchain_ollama import OllamaLLM
from tqdm import tqdm

def procesar_y_consultar(
    max_pages=None,
    max_tokens=200,
    embedding_model="deepseek-r1:8b",
    llm_model="deepseek-r1:8b"
):
    print("🔍 Cargando documentos PDF...")
    documentos = cargar_documentos_locales(max_pages)
    if not documentos:
        print("❌ No se encontraron documentos válidos.")
        return None

    print(f"📄 {len(documentos)} documentos cargados. Iniciando limpieza...")
    for doc in tqdm(documentos, desc="🧹 Limpiando texto"):
        doc.page_content = limpiar_texto(doc.page_content)

    print("✂️ Dividiendo documentos con spaCy (modo semántico)...")
    documentos_divididos = dividir_por_oraciones(documentos, max_tokens=max_tokens)
    
    print("📦 Creando vectorstore con embeddings...")
    vectorstore = crear_vectorstore(documentos_divididos, model_name=embedding_model)

    print("🔁 Configurando sistema de recuperación...")
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    
    print(f"🧠 Cargando modelo LLM: {llm_model}")
    llm = OllamaLLM(model=llm_model, temperature=0.1)

    # 🧾 Resumen final del proceso
    print("\n🧾  Resumen del proceso:")
    print(f"   📚 Documentos procesados: {len(documentos)}")
    print(f"   📄 Fragmentos generados: {len(documentos_divididos)}")
    print(f"   🧠 Modelo de embeddings: {embedding_model}")
    print(f"   🤖 Modelo de respuesta: {llm_model}")
    print(f"   ✅ Listo para consultas interactivas.\n")

    return RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever)
