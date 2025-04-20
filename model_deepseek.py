from utils.qa_chain import procesar_y_consultar
from utils.interactive import hacer_consulta

if __name__ == "__main__":
    qa_chain = procesar_y_consultar(
        max_pages=100,
        max_tokens=200,
        embedding_model="deepseek-r1:8b",
        llm_model="deepseek-r1:8b"
    )
    hacer_consulta(qa_chain)
