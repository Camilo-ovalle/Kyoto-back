#!/bin/bash

echo "🎯 Creando entorno virtual..."
python -m venv venv
source venv/bin/activate

echo "📦 Instalando dependencias..."
pip install --upgrade pip
pip install -r requirements.txt

echo "🧠 Descargando modelo de spaCy en español..."
python -m spacy download es_core_news_md

echo "🚀 Listo. Ejecuta el proyecto con:"
echo "source venv/bin/activate && python model_deepseek.py"
echo "Recuerda activar el entorno virtual cada vez que trabajes en este proyecto."