"""Chatbot conversacional de ejemplo con la API de Anthropic.

Requisitos:
    python -m pip install anthropic python-dotenv

Configuración:
    Define ANTHROPIC_API_KEY en el entorno o en un archivo .env junto a este script.
    Ejemplo de .env: ANTHROPIC_API_KEY=tu_clave_de_api

Ejecución:
    python Chatbot_Anthropic_Ejemplo.py

Cada turno hace una solicitud a la API y puede generar cargos. Escribe "salir"
para terminar la conversación.
"""

import os
from pathlib import Path

from anthropic import APIError, Anthropic
from dotenv import load_dotenv


MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5-6")
MAX_TOKENS = 500


def create_client() -> Anthropic:
    """Carga la configuración local y crea un cliente autenticado."""
    load_dotenv()  # Permite cargar .env desde el directorio de ejecución.
    load_dotenv(Path(__file__).resolve().with_name(".env"), override=False)

    if not os.getenv("ANTHROPIC_API_KEY"):
        raise RuntimeError(
            "Falta ANTHROPIC_API_KEY. Configúrala como variable de entorno "
            "o en un archivo .env junto a este script."
        )

    return Anthropic()


def chat(client: Anthropic, messages: list[dict[str, str]]) -> str:
    """Envía el historial a Claude y devuelve el texto de la respuesta."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        messages=messages,
    )
    return "".join(
        block.text
        for block in response.content
        if getattr(block, "type", None) == "text"
    )


def run_chatbot() -> None:
    """Ejecuta una conversación interactiva que conserva el contexto."""
    client = create_client()
    messages: list[dict[str, str]] = []
    print(f"Chatbot listo ({MODEL}). Escribe 'salir' para terminar.\n")

    while True:
        try:
            user_input = input("Tú: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nChat finalizado.")
            break

        if user_input.lower() in {"salir", "exit", "quit"}:
            print("Chat finalizado.")
            break
        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})
        try:
            answer = chat(client, messages)
        except APIError as error:
            # Quita el turno fallido para que el historial siga siendo válido.
            messages.pop()
            print(f"Error de la API de Anthropic: {error}\n")
            continue

        messages.append({"role": "assistant", "content": answer})
        print(f"Claude: {answer}\n")


if __name__ == "__main__":
    try:
        run_chatbot()
    except RuntimeError as error:
        raise SystemExit(str(error)) from error
