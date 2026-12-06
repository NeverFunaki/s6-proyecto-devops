"""Pruebas básicas de la API (se ejecutan en el pipeline y en local)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from app import app  # noqa: E402


def cliente():
    app.config["TESTING"] = True
    return app.test_client()


def test_health_responde_ok():
    resp = cliente().get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_documentos_devuelve_catalogo():
    resp = cliente().get("/api/documentos")
    datos = resp.get_json()
    assert resp.status_code == 200
    assert datos["total"] == len(datos["documentos"]) > 0
    assert "Normativa" in datos["categorias"]


def test_documentos_filtra_por_categoria():
    resp = cliente().get("/api/documentos?categoria=Normativa")
    datos = resp.get_json()
    assert datos["total"] >= 1
    assert all(d["categoria"] == "Normativa" for d in datos["documentos"])
