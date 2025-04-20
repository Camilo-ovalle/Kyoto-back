# Kyoto Back

**Kyoto Back** es un backend modular diseñado para procesar documentos PDF legales, extraer su contenido, generar embeddings semánticos y permitir consultas inteligentes a través de modelos de lenguaje como DeepSeek usando `Ollama`. Este sistema está orientado a ayudar a los conductores del territorio colombiano a comprender mejor el Código Nacional de Tránsito.

---

## 🚀 Características

- 📄 Extracción de texto desde documentos PDF legales.
- ✂️ Limpieza automática de texto (remoción de encabezados y formatos repetitivos).
- 🧠 División semántica por oraciones con spaCy.
- 📦 Generación de embeddings con `Ollama` y almacenamiento con `ChromaDB`.
- 🔁 Flujo interactivo de preguntas y respuestas con LLM.
- 🧩 Estructura modular lista para extender como API o dashboard visual.

---

## 🛠️ Requisitos

> [!NOTE]
> recuerda que debes tener [Ollama](https://ollama.com/) corriendo localmente para usar los modelos

- **Python** 3.9 o superior
- Dependencias listadas en `requirements.txt`

---

## 🧪 ¿Cómo ejecutar este proyecto?

Sigue estos pasos para poner en marcha Kyoto Back en menos de 2 minutos:

### 1. Clona el repositorio

```bash
git clone <repository-url>
cd kyoto_back
```

### 2. Ejecuta el instalador automático

Este script instalará todas las dependencias, creará el entorno virtual y descargará modelos necesarios.

```bash
bash setup.sh
```

### 3. Activa el entorno virtual

```bash
# En Linux o macOS
source venv/bin/activate

# En Windows (CMD)
venv\Scripts\activate

# En Windows (PowerShell)
.\venv\Scripts\Activate.ps1
```

### 4. Ejecuta el modelo

```bash
python model_deepseek.py
```

Verás mensajes en consola indicando el progreso mientras:

- Carga tus PDFs desde la carpeta `uploads/`
- Limpia y fragmenta el texto
- Genera embeddings
- Inicia el sistema de preguntas y respuestas

---

## 💡 Ejemplo de uso

1. Coloca un archivo PDF (como la Ley 769 de 2002) dentro del directorio `uploads/`.
2. Ejecuta el sistema.
3. Escribe preguntas como:

```
❓ ¿Qué dice el artículo 2?
❓ ¿Quién regula el tránsito en zonas urbanas?
❓ ¿Cuáles son las funciones de la Superintendencia de Transporte?
```

---

## 📁 Estructura del proyecto

```
kyoto_back/
├── model_deepseek.py            # Script principal para carga, embeddings y consulta
├── setup.sh                     # Instalador automático
├── requirements.txt             # Dependencias del entorno
├── uploads/                     # Carpeta para PDFs de entrada
├── vectordb/                    # Carpeta de embeddings persistidos
├── utils/
│   ├── __init__.py
│   ├── loader.py                # Función para cargar documentos PDF
│   ├── textCleaning.py          # Limpieza de encabezados y espacios
│   ├── splitters.py             # División por oraciones (spaCy)
│   ├── vectorstore.py           # Generación y almacenamiento de embeddings
│   ├── qa_chain.py              # Flujo principal de procesamiento y consulta
│   └── interactive.py           # Consola de preguntas/respuestas
└── README.md
```

---

## 📦 Requisitos

- **Python 3.9 o superior**
- Tener [Ollama](https://ollama.com/) funcionando localmente con un modelo compatible (ej. `deepseek-r1:8b`)
- Espacio suficiente para procesar documentos PDF y generar embeddings

---

## ✅ Próximos pasos

- 📄 Exportar logs de sesión a archivo `.txt` o `.json`
- 🌐 Servir como API REST usando FastAPI
- 🖼️ Crear dashboard visual con Streamlit
- 🔐 Añadir autenticación y gestión de usuarios

---

## 👨‍💻 Cómo contribuir

Pull requests son bienvenidas. Puedes mejorar el flujo, añadir nuevas funcionalidades o simplemente limpiar código. ¡Toda ayuda cuenta!

1. Haz un fork de este repositorio.
2. Crea una nueva rama: `git checkout -b feature/nombre-rama`
3. Realiza tus cambios y haz commit: `git commit -m 'feat: lo que hiciste'`
4. Sube los cambios: `git push origin feature/nombre-rama`
5. Abre un Pull Request

---

## 📄 Licencia

MIT © [Tu nombre o equipo]

---

## 📬 Contacto

¿Dudas, mejoras o soporte? Escríbeme a: [tu-email@example.com]
