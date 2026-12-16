import requests

from config import OLLAMA_BASE_URL, REQUEST_TIMEOUT, DEFAULT_MODEL, DEFAULT_SYSTEM_PROMPT


class OllamaError(Exception):
    """Erreur de communication avec Ollama."""


def _extract_error(response: requests.Response) -> str:
    """Récupère le message d'erreur renvoyé par Ollama, s'il existe."""
    try:
        return response.json().get("error", response.text)
    except ValueError:
        return response.text


def list_models() -> list[str]:
    """Retourne les noms des modèles installés localement."""
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=5)
        response.raise_for_status()
    except requests.exceptions.ConnectionError:
        raise OllamaError("Impossible de joindre Ollama. Vérifie qu'il est lancé.")
    except requests.exceptions.Timeout:
        raise OllamaError("Ollama ne répond pas (délai dépassé).")
    except requests.exceptions.RequestException as e:
        raise OllamaError(f"Erreur lors de la récupération des modèles : {e}")
    return [m["name"] for m in response.json().get("models", [])]


def chat(model: str, messages: list[dict], temperature: float | None = None) -> str:
    """Envoie la conversation complète au modèle et retourne sa réponse."""
    payload = {"model": model, "messages": messages, "stream": False}
    if temperature is not None:
        payload["options"] = {"temperature": temperature}

    try:
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/chat", json=payload, timeout=REQUEST_TIMEOUT
        )
    except requests.exceptions.ConnectionError:
        raise OllamaError("Impossible de joindre Ollama. Vérifie qu'il est lancé.")
    except requests.exceptions.Timeout:
        raise OllamaError("Le modèle met trop de temps à répondre.")
    except requests.exceptions.RequestException as e:
        raise OllamaError(f"Erreur de communication : {e}")

    if response.status_code == 404:
        raise OllamaError(f"Modèle introuvable : {_extract_error(response)}")
    if not response.ok:
        raise OllamaError(f"Erreur Ollama ({response.status_code}) : {_extract_error(response)}")

    return response.json()["message"]["content"]


if __name__ == "__main__":
    # Petit test manuel : python llm.py
    try:
        print("Modèles disponibles :", list_models())
        messages = [
            {"role": "system", "content": DEFAULT_SYSTEM_PROMPT},
            {"role": "user", "content": "Je m'appelle Karim."},
        ]
        reply = chat(DEFAULT_MODEL, messages)
        print("Assistant :", reply)

        messages.append({"role": "assistant", "content": reply})
        messages.append({"role": "user", "content": "Comment je m'appelle ?"})
        print("Assistant :", chat(DEFAULT_MODEL, messages))
    except OllamaError as e:
        print("Erreur :", e)