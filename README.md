# Analizador de PDF con IA

Aplicación que permite subir documentos PDF y hacer preguntas sobre su contenido usando Claude AI.

## Características
- Extracción de texto de archivos PDF
- Preguntas y respuestas basadas en el contenido del documento
- Interfaz web con Flask

## Tecnologías
- Python
- Anthropic Claude API
- PyMuPDF (extracción de PDF)
- Flask

## Instalación
1. Clona el repositorio
2. Instala dependencias: `pip install -r requirements.txt`
3. Crea un archivo `.env` con tu API key: `ANTHROPIC_API_KEY=tu_key`
4. Ejecuta: `python app.py`
5. Abre: http://127.0.0.1:5000