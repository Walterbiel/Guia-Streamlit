# ============================================================
# 02_graficos_nativos.py — Gráficos nativos do Streamlit
# ============================================================
# Objetivo: Usar os gráficos embutidos do Streamlit:
#   st.line_chart, st.bar_chart, st.area_chart, st.scatter_chart
#   e st.map para geolocalização.
#
# Como executar:
#   streamlit run 02_dados_e_visualizacao/02_graficos_nativos.py
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Gráficos Nativos", page_icon="📈", layout="wide")

st.title("📈 Gráficos Nativos do Streamlit")
st.markdown("Gráficos prontos para usar, sem bibliotecas externas.")

# ─────────────────────────────────────────────
# DADOS DE EXEMPLO
# ─────────────────────────────────────────────
np.random.seed(0)

# Série temporal de vendas por produto
datas = pd.date_range("2024-01-01", periods=52, freq="W")
df_series = pd.DataFrame({
    "Notebook": np.cumsum(np.random.randn(52) * 100 + 500),
    "Monitor":  np.cumsum(np.random.randn(52) * 80 + 300),
    "Teclado":  np.cumsum(np.random.randn(52) * 60 + 200),
}, index=datas)

# Dados de vendas por categoria
df_categorias = pd.DataFrame({
    "Categoria": ["Hardware", "Periférico", "Software", "Serviços"],
    "Vendas":    [45000, 32000, 18000, 25000]
}).set_index("Categoria")

st.divider()

# ─────────────────────────────────────────────
# LINE CHART — gráfico de linha (série temporal)
# ─────────────────────────────────────────────
st.header("1. Line Chart — st.line_chart")

st.line_chart(
    df_series,
    use_container_width=True,
    height=300
)

st.caption("Gráfico de linha mostrando evolução acumulada de vendas por produto em 2024.")

st.divider()

# ─────────────────────────────────────────────
# AREA CHART — gráfico de área preenchida
# ─────────────────────────────────────────────
st.header("2. Area Chart — st.area_chart")

st.area_chart(
    df_series,
    use_container_width=True,
    height=300
)

st.caption("Ideal para mostrar volume ou proporção ao longo do tempo.")

st.divider()

# ─────────────────────────────────────────────
# BAR CHART — gráfico de barras
# ─────────────────────────────────────────────
st.header("3. Bar Chart — st.bar_chart")

st.bar_chart(
    df_categorias,
    use_container_width=True,
    height=300,
    color="#FF4B4B"   # Cor personalizada (hex)
)

st.caption("Comparação de vendas por categoria.")

st.divider()

# ─────────────────────────────────────────────
# SCATTER CHART — gráfico de dispersão
# ─────────────────────────────────────────────
st.header("4. Scatter Chart — st.scatter_chart")

n_pontos = 100
df_scatter = pd.DataFrame({
    "Investimento (R$)":   np.random.uniform(1000, 50000, n_pontos),
    "Retorno (R$)":        np.random.uniform(500, 80000, n_pontos),
    "Categoria":           np.random.choice(["A", "B", "C"], n_pontos)
})

st.scatter_chart(
    df_scatter,
    x="Investimento (R$)",   # Eixo X
    y="Retorno (R$)",        # Eixo Y
    color="Categoria",        # Cor por categoria
    use_container_width=True,
    height=350
)

st.caption("Relação entre investimento e retorno por categoria.")

st.divider()

# ─────────────────────────────────────────────
# MAP — mapa geográfico com pontos
# Requer colunas 'lat' e 'lon'.
# ─────────────────────────────────────────────
st.header("5. Mapa — st.map")

# Cidades brasileiras (coordenadas aproximadas)
df_cidades = pd.DataFrame({
    "cidade": ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Brasília",
               "Salvador", "Fortaleza", "Curitiba", "Manaus", "Recife", "Porto Alegre"],
    "lat": [-23.55, -22.91, -19.92, -15.78, -12.97, -3.73, -25.43, -3.10, -8.05, -30.03],
    "lon": [-46.63, -43.17, -43.94, -47.93, -38.50, -38.54, -49.27, -60.02, -34.88, -51.20],
    "vendas": [125000, 98000, 67000, 54000, 43000, 38000, 72000, 28000, 45000, 61000]
})

st.map(
    df_cidades,
    latitude="lat",
    longitude="lon",
    size="vendas",    # Tamanho do ponto baseado no valor
    color="#FF4B4B"
)

st.caption("Distribuição geográfica de vendas por cidade.")
