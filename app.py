import anthropic
import fitz
import os
import base64
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
cliente = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def extraer_texto_pdf(ruta):
    doc = fitz.open(ruta)
    texto = ""
    for pagina in doc:
        texto += pagina.get_text()
    return texto

def analizar_pdf(texto, pregunta):
    respuesta = cliente.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system=f"""Eres un asistente experto en análisis de documentos.
Responde basándote ÚNICAMENTE en el siguiente documento:

{texto[:8000]}

Si la respuesta no está en el documento, dilo claramente.""",
        messages=[{"role": "user", "content": pregunta}]
    )
    return respuesta.content[0].text

texto_actual = ""

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/subir", methods=["POST"])
def subir():
    global texto_actual
    if "pdf" not in request.files:
        return jsonify({"error": "No se subió ningún archivo"})
    
    archivo = request.files["pdf"]
    if archivo.filename == "":
        return jsonify({"error": "No se seleccionó archivo"})
    
    ruta = os.path.join(UPLOAD_FOLDER, archivo.filename)
    archivo.save(ruta)
    texto_actual = extraer_texto_pdf(ruta)
    
    return jsonify({"mensaje": f"PDF cargado: {archivo.filename} ({len(texto_actual)} caracteres)"})

@app.route("/preguntar", methods=["POST"])
def preguntar():
    global texto_actual
    if not texto_actual:
        return jsonify({"respuesta": "Primero sube un PDF."})
    
    data = request.json
    pregunta = data.get("pregunta", "")
    respuesta = analizar_pdf(texto_actual, pregunta)
    return jsonify({"respuesta": respuesta})

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)