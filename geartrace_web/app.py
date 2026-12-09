"""Front web de GearTrace (artefacto geartrace_web, Vercel).

Infraestructura, no es una clase del diagrama. Sin base de datos: las clases
VistaX llaman a la API (API_URL) por httpx.
"""
import os
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

RAIZ = Path(__file__).resolve().parent
API_URL = os.getenv("API_URL", "http://localhost:8000")

app = FastAPI(title="GearTrace Web", version="0.1.0")
app.mount("/static", StaticFiles(directory=RAIZ / "static"), name="static")
plantillas = Jinja2Templates(directory=RAIZ / "templates")


@app.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return plantillas.TemplateResponse(request, "base.html", {"titulo": "Inicio"})


@app.get("/salud")
def salud() -> dict:
    return {"estado": "ok"}
