# ============================================================
# 01_hello_world.py — Primeiro app com Streamlit
# ============================================================
# Objetivo: Entender a estrutura básica de um app Streamlit.
#
# Como executar:
#   streamlit run 01_fundamentos/01_hello_world.py
# ============================================================

# Importação principal — sempre necessária
import streamlit as st

# ─────────────────────────────────────────────
# CONFIGURAÇÃO DA PÁGINA
# Deve ser a PRIMEIRA chamada Streamlit no script.
# Configura título da aba, ícone, layout e sidebar.
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Hello Streamlit",        # Título exibido na aba do navegador
    page_icon="👋",                       # Ícone da aba (emoji ou caminho de imagem)
    layout="centered",                   # "centered" ou "wide"
    initial_sidebar_state="auto"         # "auto", "expanded" ou "collapsed"
)

# ─────────────────────────────────────────────
# TÍTULO PRINCIPAL
# st.title() exibe texto grande no topo da página.
# ─────────────────────────────────────────────
st.title("👋 Olá, Streamlit!")

# ─────────────────────────────────────────────
# SUBTÍTULO
# st.header() é menor que title mas maior que subheader.
# ─────────────────────────────────────────────
st.header("Seu primeiro app web com Python puro")

# ─────────────────────────────────────────────
# TEXTO SIMPLES
# st.write() é o comando mais versátil do Streamlit.
# Aceita texto, números, DataFrames, figuras, etc.
# ─────────────────────────────────────────────
st.write("Bem-vindo ao guia completo de Streamlit!")
st.write("Com Streamlit você transforma scripts Python em apps web interativos.")

# ─────────────────────────────────────────────
# DIVISOR VISUAL
# Insere uma linha horizontal para separar seções.
# ─────────────────────────────────────────────
st.divider()

# ─────────────────────────────────────────────
# BALÃO DE CELEBRAÇÃO
# Efeito visual para engajar o usuário.
# ─────────────────────────────────────────────
st.balloons()

# ─────────────────────────────────────────────
# MÉTRICAS RÁPIDAS
# st.metric() exibe KPIs com valor e variação (delta).
# ─────────────────────────────────────────────
col1, col2, col3 = st.columns(3)  # Divide a tela em 3 colunas iguais

with col1:
    st.metric(
        label="Linhas de Código",   # Rótulo
        value="10",                 # Valor principal
        delta="Suficiente!"         # Variação (texto ou número)
    )

with col2:
    st.metric(
        label="Tempo de Aprendizado",
        value="Rápido",
        delta="Muito rápido"
    )

with col3:
    st.metric(
        label="Curva de Dificuldade",
        value="Baixa",
        delta="Iniciante friendly"
    )

# ─────────────────────────────────────────────
# MENSAGEM DE SUCESSO
# st.success() exibe caixa verde de confirmação.
# Outras variações: st.info(), st.warning(), st.error()
# ─────────────────────────────────────────────
st.success("✅ Seu primeiro app Streamlit está funcionando!")
st.info("ℹ️ Edite este arquivo e salve — o app recarrega automaticamente!")
