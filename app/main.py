import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List


# Define el modelo de un solo ítem usando Pydantic
class Fruta(BaseModel):
    name: str # Cada ítem tiene un campo 'name' de tipo string

# Define el modelo para una lista de ítems
class Frutas(BaseModel):
    frutas: List[Fruta] # Una lista de objetos 

# Crea la instancia principal de la aplicación FastAPI
app = FastAPI()

# Lista de orígenes permitidos para solicitudes CORS
origins = [
    "http://localhost:3000", # Permite solicitudes desde el frontend local
    "https://example.com",   # Permite solicitudes desde el dominio 
]

# Configura el middleware de CORS para la aplicación
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,      # Permite solo los orígenes definidos
    allow_credentials=True,     # Permite el envío de credenciales 
    allow_methods=["*"],        # Permite todos los métodos HTTP (GET, POST, etc.)
    allow_headers=["*"],        # Permite todos los encabezados
)

# Base de datos en memoria para almacenar los ítems temporalmente
memory_db = {"frutas": []}

# Ruta GET para obtener todos los ítems almacenados
@app.get("/frutas", response_model=Frutas)
def get_frutas():                            # Devuelve todos los ítems almacenados en la base de datos en memoria. 
    return Frutas(frutas=memory_db["frutas"])    # El resultado se ajusta al modelo Items.

# Ruta POST para agregar un nuevo ítem a la base de datos en memoria
@app.post("/frutas")   
def add_fruta(fruta: Fruta):                   # Recibe un ítem en el cuerpo de la solicitud y lo agrega a la base de datos en memoria.
    memory_db["frutas"].append(fruta)         # Agrega el ítem a la lista de ítems en la base de datos en memoria.
    return fruta                             # Devuelve el ítem agregado como respuesta.

# Punto de entrada para ejecutar la aplicación usando uvicorn si este archivo es el principal
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)