import os
from flask import Flask, request, jsonify, Response

app = Flask(__name__)
CARPETA = os.path.dirname(os.path.abspath(__file__))

@app.get("/")
def index():
    with open(os.path.join(CARPETA, "index.html"), "r", encoding="utf-8") as f:
        html = f.read()
    return Response(html, mimetype="text/html")

@app.post("/chat")
def chat():
    data = request.get_json(silent=True) or {}
    mensaje = data.get("mensaje", "")
    # TODO: aca conecta con una IA real (OpenAI, Anthropic, etc.) usando tu API key.
    # Por ahora responde localmente para que la pagina funcione.
    respuesta = "Recibí tu mensaje: " + mensaje
    return jsonify({"respuesta": respuesta})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
