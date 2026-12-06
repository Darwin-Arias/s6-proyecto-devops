"""Pruebas básicas de la API (se ejecutan con pytest y en GitHub Actions)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from app import app  # noqa: E402


def cliente():
    app.config["TESTING"] = True
    return app.test_client()


def test_health_responde_ok():
    r = cliente().get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "funcionando"


def test_documentos_devuelve_catalogo():
    r = cliente().get("/api/documentos")
    datos = r.get_json()
    assert r.status_code == 200
    assert datos["total"] == len(datos["documentos"]) > 0
    assert {"id", "titulo", "categoria", "estado"} <= set(datos["documentos"][0])


def test_filtro_por_categoria():
    r = cliente().get("/api/documentos?categoria=Formularios")
    docs = r.get_json()["documentos"]
    assert docs and all(d["categoria"] == "Formularios" for d in docs)


def test_documento_inexistente_da_404():
    assert cliente().get("/api/documentos/999").status_code == 404
