---
title: LLM Log Analyzer
emoji: 🔍
colorFrom: blue
colorTo: green
sdk: gradio
app_file: app.py
pinned: false
---

# LLM Log Analyzer

Aplicación para extracción estructurada de logs con Python, LangChain, OpenAI, Pydantic, FastAPI y Gradio.

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env
```

Configura `OPENAI_API_KEY` en `.env`. No publiques ese archivo.

## Ejecutar Gradio

```bash
python app.py
```

## Ejecutar API REST

```bash
uvicorn main:app --reload
```

Documentación: http://127.0.0.1:8000/docs

## Pruebas

```bash
pytest -v
```

Endpoint: `POST /analyze`. Las acciones sugeridas son recomendaciones; valida permisos y reglas antes de automatizar operaciones.
