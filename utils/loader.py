import os
import glob
from langchain.document_loaders import PyPDFLoader

upload_directory = "uploads"
os.makedirs(upload_directory, exist_ok=True)

def cargar_documentos_locales(max_pages=None):
    documentos = []
    archivos_pdf = glob.glob(os.path.join(upload_directory, "*.pdf"))
    
    for archivo in archivos_pdf:
        loader = PyPDFLoader(archivo)
        data = loader.load()[:max_pages] if max_pages else loader.load()
        documentos.extend(data)
    
    return documentos
