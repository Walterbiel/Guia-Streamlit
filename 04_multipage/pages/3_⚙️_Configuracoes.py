# ============================================================
# pages/3_⚙️_Configuracoes.py — Página de Configurações
# ============================================================

import streamlit as st

st.set_page_config(page_title="Configurações", page_icon="⚙️", layout="centered")

st.title("⚙️ Configurações do App")

# Configurações persistidas no session_state
if "config" not in st.session_state:
    st.session_state.config = {
        "tema": "Claro",
        "idioma": "Português",
        "linhas_por_pagina": 50,
        "notificacoes": True,
    }

st.header("Preferências")

tema = st.radio("Tema:", ["Claro", "Escuro"], index=["Claro", "Escuro"].index(st.session_state.config["tema"]))
idioma = st.selectbox("Idioma:", ["Português", "English", "Español"])
linhas = st.slider("Linhas por página:", 10, 200, st.session_state.config["linhas_por_pagina"], step=10)
notif = st.checkbox("Ativar notificações", value=st.session_state.config["notificacoes"])

if st.button("💾 Salvar configurações", type="primary"):
    st.session_state.config = {
        "tema": tema,
        "idioma": idioma,
        "linhas_por_pagina": linhas,
        "notificacoes": notif,
    }
    st.success("✅ Configurações salvas com sucesso!")
    st.json(st.session_state.config)
