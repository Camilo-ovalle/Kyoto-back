def hacer_consulta(qa_chain):
    if not qa_chain:
        print("❌ No se pudo inicializar el sistema de consultas.")
        return
    
    print("\n=== Sistema listo para responder preguntas ===")
    while True:
        query = input("\n❓ Pregunta ('salir' para terminar): ")
        if query.lower() in ['salir', 'exit', 'quit']:
            break

        try:
            respuesta = qa_chain.run(query)
            print(f"\n🧠 Respuesta: {respuesta}\n")
        except Exception as e:
            print(f"\n❌ Error al procesar: {str(e)}\n")
