import os

import requests
import streamlit as st

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")
BASE = f"{BACKEND_URL}/agent/caroline-nomura"

st.set_page_config(page_title="ThesisFlow", page_icon="📚")
st.title("📚 ThesisFlow")
st.caption("Assistente de pesquisa acadêmica e estruturação de TCCs")

with st.sidebar:
    st.subheader("Status do agente")
    try:
        status = requests.get(f"{BASE}/health", timeout=5).json()
        st.write(f"Modo: **{status['mode']}**")
        st.write(f"Modelo: `{status['model_config']['model']}`")
        if status["mode"] == "local":
            st.warning("Sem GEMINI_API_KEY ou LangGraph: respondendo em modo local de demonstração.")
    except Exception:
        st.error(f"Backend indisponível em {BACKEND_URL}")
    if st.button("Limpar conversa"):
        st.session_state.history = []
        st.rerun()

if "history" not in st.session_state:
    st.session_state.history = []

for msg in st.session_state.history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ex.: Quais os formatos de título mais usados em TCC de computação?"):
    with st.chat_message("user"):
        st.markdown(prompt)

    payload = {"message": prompt, "history": st.session_state.history}
    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            try:
                r = requests.post(f"{BASE}/chat", json=payload, timeout=60)
                if r.ok:
                    answer = r.json()["response"]
                else:
                    try:
                        detail = r.json().get("detail", r.text)
                    except Exception:
                        detail = r.text
                    answer = f"Erro {r.status_code} do backend: {detail}"
            except Exception as exc:
                answer = f"Erro ao falar com o backend: {exc}"
        st.markdown(answer)

    st.session_state.history += [
        {"role": "user", "content": prompt},
        {"role": "assistant", "content": answer},
    ]
