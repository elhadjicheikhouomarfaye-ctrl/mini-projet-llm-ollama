OLLAMA_BASE_URL = "http://localhost:11434"
DEFAULT_MODEL = "llama3.2"
REQUEST_TIMEOUT = 120  # secondes

DEFAULT_SYSTEM_PROMPT = (
    "Tu es un assistant conversationnel utile, clair et concis. "
    "Tu réponds en français, sauf si l'utilisateur demande une autre langue. "
    "Si tu ne sais pas, dis-le honnêtement au lieu d'inventer."
)