"""API Flask del catálogo simulado de documentos (Semana 6 - DevOps)."""
import os
from datetime import datetime, timezone

from flask import Flask, jsonify, request

app = Flask(__name__)
# Valor sensible: viene de variable de entorno (nunca escrito en el código)
app.config["SECRET_KEY"] = os.environ.get("API_SECRET_KEY", "solo-para-pruebas-locales")

# Datos simulados: catálogo de documentos de consulta de una unidad administrativa
DOCUMENTOS = [
    {"id": 1, "titulo": "Manual de procedimientos internos", "categoria": "Procedimientos", "version": "2.1", "estado": "Vigente"},
    {"id": 2, "titulo": "Protocolo de atención de solicitudes", "categoria": "Procedimientos", "version": "1.4", "estado": "Vigente"},
    {"id": 3, "titulo": "Política de uso de carpetas compartidas", "categoria": "Políticas", "version": "1.0", "estado": "Vigente"},
    {"id": 4, "titulo": "Política de respaldo de información", "categoria": "Políticas", "version": "3.0", "estado": "En revisión"},
    {"id": 5, "titulo": "Formulario de solicitud de acceso", "categoria": "Formularios", "version": "1.2", "estado": "Vigente"},
    {"id": 6, "titulo": "Formulario de rendición de gastos", "categoria": "Formularios", "version": "2.0", "estado": "Obsoleto"},
    {"id": 7, "titulo": "Guía de archivo y nomenclatura", "categoria": "Guías", "version": "1.1", "estado": "Vigente"},
]


@app.route("/health")
def health():
    """Endpoint de estado del servicio (lo usa el healthcheck de Compose)."""
    return jsonify(
        status="ok",
        servicio="api",
        entorno=os.environ.get("APP_ENV", "local"),
        hora_utc=datetime.now(timezone.utc).isoformat(timespec="seconds"),
    )


@app.route("/api/documentos")
def listar_documentos():
    """Lista el catálogo. Admite filtro opcional: /api/documentos?categoria=Políticas"""
    categoria = request.args.get("categoria")
    datos = DOCUMENTOS
    if categoria:
        datos = [d for d in DOCUMENTOS if d["categoria"].lower() == categoria.lower()]
    return jsonify(total=len(datos), documentos=datos)


@app.route("/api/documentos/<int:doc_id>")
def obtener_documento(doc_id):
    """Devuelve un documento por id, con su categoría."""
    for d in DOCUMENTOS:
        if d["id"] == doc_id:
            return jsonify(d)
    return jsonify(error="Documento no encontrado"), 404


@app.route("/api/categorias")
def listar_categorias():
    """Lista las categorías disponibles en el catálogo."""
    return jsonify(categorias=sorted({d["categoria"] for d in DOCUMENTOS}))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
