"""API Flask - Catálogo simulado de documentos de consulta.

Endpoints:
    GET /health          -> estado del servicio
    GET /api/documentos  -> catálogo simulado (filtro opcional ?categoria=)
"""
import os

from flask import Flask, jsonify, request

app = Flask(__name__)

# Datos simulados: no se usa base de datos ni información real.
DOCUMENTOS = [
    {"id": 1, "titulo": "Reglamento interno de la unidad", "categoria": "Normativa", "version": "3.1", "estado": "Vigente"},
    {"id": 2, "titulo": "Procedimiento de solicitud de permisos", "categoria": "Procedimientos", "version": "2.0", "estado": "Vigente"},
    {"id": 3, "titulo": "Formulario de rendición de gastos", "categoria": "Formularios", "version": "1.4", "estado": "Vigente"},
    {"id": 4, "titulo": "Circular de horarios de atención", "categoria": "Circulares", "version": "1.0", "estado": "Vigente"},
    {"id": 5, "titulo": "Manual de uso de carpetas compartidas", "categoria": "Manuales", "version": "2.2", "estado": "En revisión"},
    {"id": 6, "titulo": "Reglamento de teletrabajo (versión anterior)", "categoria": "Normativa", "version": "1.0", "estado": "Obsoleto"},
]


@app.route("/health")
def health():
    """Comprobación de estado usada por healthchecks y por el pipeline."""
    return jsonify({
        "status": "ok",
        "servicio": "api-catalogo-documentos",
        "entorno": os.getenv("APP_ENV", "desarrollo"),
    })


@app.route("/api/documentos")
def documentos():
    """Entrega el catálogo simulado, con filtro opcional por categoría."""
    categoria = request.args.get("categoria")
    datos = DOCUMENTOS
    if categoria:
        datos = [d for d in DOCUMENTOS if d["categoria"].lower() == categoria.lower()]
    categorias = sorted({d["categoria"] for d in DOCUMENTOS})
    return jsonify({"total": len(datos), "categorias": categorias, "documentos": datos})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("API_PORT", "5000")))
