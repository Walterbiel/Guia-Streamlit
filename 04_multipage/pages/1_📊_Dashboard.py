# ============================================================
# pages/1_📊_Dashboard.py — Página de Dashboard
# ============================================================
# Objetivo: Demonstrar como criar apps multipágina no Streamlit.
#
# REGRA DE NOMES:
#   Arquivos na pasta /pages/ são detectados automaticamente.
#   Formato: "N_emoji_Nome.py"
#   Ex: "1_📊_Dashboard.py" → aparece como "📊 Dashboard" no menu
#
# Como executar (a partir da pasta raiz):
#   streamlit run 04_multipage/app_principal.py
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")

st.title("📊 Dashboard de Vendas")

# Dados compartilhados via session_state ou gerados localmente
np.random.seed(10)
n = 100

df = pd.DataFrame({
    "mês":      pd.date_range("2024-01-01", periods=n, freq="W"),
    "produto":  np.random.choice(["Notebook", "Monitor", "Teclado"], n),
    "vendas":   np.random.randint(1000, 50000, n),
    "lucro":    np.random.randint(100, 10000, n),
})

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Total de Vendas", f"R$ {df['vendas'].sum():,.0f}", "+12%")
col2.metric("Total de Lucro", f"R$ {df['lucro'].sum():,.0f}", "+8%")
col3.metric("Registros", len(df))

st.divider()

# Gráfico de linha
fig = px.line(
    df.groupby(["mês", "produto"])["vendas"].sum().reset_index(),
    x="mês", y="vendas", color="produto",
    title="Evolução de Vendas por Produto"
)
st.plotly_chart(fig, use_container_width=True)
