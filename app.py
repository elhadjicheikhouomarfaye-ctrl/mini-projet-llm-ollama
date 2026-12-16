import streamlit as st

from config import DEFAULT_MODEL, DEFAULT_SYSTEM_PROMPT
from llm import OllamaError, chat, list_models
from utils.history import (
    add_message,
    new_history,
    update_system_prompt,
    visible_messages,
)

st.set_page_config(page_title="Assistant LLM local", page_icon="🤖")
st.title("🤖 Assistant conversationnel local")

# --- État de session : conservé entre deux interactions ---
if "history" not in st.session_state:
    st.session_state.history = new_history(DEFAULT_SYSTEM_PROMPT)

# --- Barre latérale : paramètres ---
with st.sidebar:
    st.header("Paramètres")

    try:
        models = list_models()
    except OllamaError as e:
        models = []
        st.error(str(e))

    if models:
        default_index = next(
            (i for i, m in enumerate(models) if m.split(":")[0] == DEFAULT_MODEL), 0
        )
        model = st.selectbox("Modèle", models, index=default_index)
    else:
        model = None
        st.warning("Aucun modèle disponible. Lance Ollama puis recharge la page.")

    system_prompt = st.text_area(
        "Prompt système", value=DEFAULT_SYSTEM_PROMPT, height=180
    )
    update_system_prompt(st.session_state.history, system_prompt)

    if st.button("🗑️ Nouvelle conversation"):
        st.session_state.history = new_history(system_prompt)
        st.rerun()

# --- Affichage de la conversation ---
for msg in visible_messages(st.session_state.history):
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- Saisie d'une nouvelle question ---
if prompt := st.chat_input("Pose ta question...", disabled=model is None):
    add_message(st.session_state.history, "user", prompt)
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Le modèle réfléchit..."):
            try:
                reply = chat(model, st.session_state.history)
            except OllamaError as e:
                st.error(str(e))
                # On retire la question sans réponse pour garder un historique cohérent
                st.session_state.history.pop()
            else:
                st.markdown(reply)
                add_message(st.session_state.history, "assistant", reply)