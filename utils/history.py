"""Gestion de l'historique d'une conversation.

L'historique est une liste de messages au format attendu par Ollama :
{"role": "system" | "user" | "assistant", "content": "..."}
Le premier message est toujours le prompt système.
"""


def new_history(system_prompt: str) -> list[dict]:
    """Crée une nouvelle conversation contenant uniquement le prompt système."""
    return [{"role": "system", "content": system_prompt}]


def add_message(history: list[dict], role: str, content: str) -> None:
    """Ajoute un message à la fin de l'historique."""
    history.append({"role": role, "content": content})


def update_system_prompt(history: list[dict], system_prompt: str) -> None:
    """Remplace le prompt système (premier message de l'historique)."""
    if history and history[0]["role"] == "system":
        history[0]["content"] = system_prompt
    else:
        history.insert(0, {"role": "system", "content": system_prompt})


def visible_messages(history: list[dict]) -> list[dict]:
    """Retourne les messages à afficher (sans le prompt système)."""
    return [m for m in history if m["role"] != "system"]