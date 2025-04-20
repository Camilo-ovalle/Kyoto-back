import spacy
from langchain.schema import Document

# Cargar modelo de lenguaje en español
nlp = spacy.load("es_core_news_md")

def dividir_por_oraciones(documentos, max_tokens=200):
    """
    Divide documentos en fragmentos semánticos basados en oraciones con spaCy.
    Cada fragmento agrupa oraciones hasta alcanzar max_tokens.
    """
    documentos_divididos = []

    for doc in documentos:
        texto = doc.page_content
        parsed = nlp(texto)

        chunk = ""
        token_count = 0

        for sent in parsed.sents:
            sent_text = sent.text.strip()
            sent_tokens = len(sent)

            if token_count + sent_tokens > max_tokens:
                if chunk:
                    documentos_divididos.append(Document(page_content=chunk.strip(), metadata=doc.metadata))
                chunk = sent_text
                token_count = sent_tokens
            else:
                chunk += " " + sent_text
                token_count += sent_tokens

        # Agregar último chunk
        if chunk:
            documentos_divididos.append(Document(page_content=chunk.strip(), metadata=doc.metadata))

    print(f"Total de fragmentos con spaCy: {len(documentos_divididos)}")
    return documentos_divididos
