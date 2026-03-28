# ============================================================
# pages/2_📋_Dados.py — Página de Dados Brutos
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Dados", page_icon="📋", layout="wide")

st.title("📋 Dados Brutos")

np.random.seed(20)
n = 200

df = pd.DataFrame({
    "ID":       range(1, n + 1),
    "Produto":  np.random.choice(["Notebook", "Monitor", "Teclado", "Mouse"], n),
    "Região":   np.random.choice(["Norte", "Sul", "Leste", "Oeste"], n),
    "Vendedor": np.random.choice(["Ana", "Bruno", "Carlos"], n),
    "Vendas":   np.random.randint(500, 30000, n),
    "Data":     pd.date_range("2024-01-01", periods=n, freq="D")
})

# Filtros
with st.sidebar:
    st.header("🔍 Filtros")
    produto = st.multiselect("Produto:", df["Produto"].unique(), default=df["Produto"].unique())
    regiao = st.multiselect("Região:", df["Região"].unique(), default=df["Região"].unique())

df_f = df[df["Produto"].isin(produto) & df["Região"].isin(regiao)]

st.write(f"Exibindo **{len(df_f)}** de **{len(df)}** registros")
st.dataframe(df_f, use_container_width=True, height=450)

# Download
st.download_button(
    "⬇️ Exportar CSV",
    df_f.to_csv(index=False).encode("utf-8"),
    "dados_filtrados.csv",
    "text/csv"
)
