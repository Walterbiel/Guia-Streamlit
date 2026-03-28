# ============================================================
# 03_graficos_plotly.py — Gráficos interativos com Plotly
# ============================================================
# Objetivo: Criar visualizações avançadas e interativas com Plotly Express
#   e integrá-las ao Streamlit com st.plotly_chart().
#
# Plotly Express vs Plotly Graph Objects:
#   - plotly.express (px): API simplificada, ideal para a maioria dos casos
#   - plotly.graph_objects (go): API de baixo nível, total controle
#
# Como executar:
#   streamlit run 02_dados_e_visualizacao/03_graficos_plotly.py
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="Plotly", page_icon="📊", layout="wide")

st.title("📊 Gráficos Interativos com Plotly")

# ─────────────────────────────────────────────
# GERAÇÃO DE DADOS
# ─────────────────────────────────────────────
np.random.seed(42)
n = 200

df = pd.DataFrame({
    "Mês":      pd.date_range("2023-01-01", periods=n, freq="D"),
    "Produto":  np.random.choice(["Notebook", "Monitor", "Teclado", "Mouse"], n),
    "Região":   np.random.choice(["Norte", "Sul", "Leste", "Oeste"], n),
    "Vendas":   np.random.randint(1000, 50000, n),
    "Lucro":    np.random.randint(100, 10000, n),
    "Qtd":      np.random.randint(1, 100, n),
})

# ─────────────────────────────────────────────
# FILTROS
# ─────────────────────────────────────────────
with st.sidebar:
    st.header("🔍 Filtros")
    produto_sel = st.multiselect("Produtos:", df["Produto"].unique(), default=df["Produto"].unique())
    regiao_sel = st.multiselect("Regiões:", df["Região"].unique(), default=df["Região"].unique())

df_f = df[df["Produto"].isin(produto_sel) & df["Região"].isin(regiao_sel)]

st.divider()

# ─────────────────────────────────────────────
# 1. GRÁFICO DE BARRAS — px.bar
# ─────────────────────────────────────────────
st.header("1. Gráfico de Barras — px.bar")

vendas_por_produto = df_f.groupby("Produto")["Vendas"].sum().reset_index()

fig_bar = px.bar(
    vendas_por_produto,
    x="Produto",
    y="Vendas",
    color="Produto",                    # Cor diferente por produto
    title="Total de Vendas por Produto",
    text_auto=True,                     # Exibe valor sobre cada barra
    color_discrete_sequence=px.colors.qualitative.Set2  # Paleta de cores
)

# Customiza o layout do gráfico
fig_bar.update_layout(
    xaxis_title="Produto",
    yaxis_title="Vendas (R$)",
    showlegend=False,
    height=400
)

# Renderiza no Streamlit
st.plotly_chart(fig_bar, use_container_width=True)

st.divider()

# ─────────────────────────────────────────────
# 2. GRÁFICO DE LINHA — px.line
# ─────────────────────────────────────────────
st.header("2. Série Temporal — px.line")

vendas_tempo = df_f.groupby(["Mês", "Produto"])["Vendas"].sum().reset_index()

fig_line = px.line(
    vendas_tempo,
    x="Mês",
    y="Vendas",
    color="Produto",           # Uma linha por produto
    title="Evolução de Vendas por Produto",
    markers=True,              # Adiciona marcadores nos pontos
    line_shape="spline"        # Linha suavizada (spline) ou "linear"
)

fig_line.update_layout(height=400)
st.plotly_chart(fig_line, use_container_width=True)

st.divider()

# ─────────────────────────────────────────────
# 3. GRÁFICO DE PIZZA — px.pie
# ─────────────────────────────────────────────
st.header("3. Gráfico de Pizza — px.pie")

col1, col2 = st.columns(2)

with col1:
    vendas_regiao = df_f.groupby("Região")["Vendas"].sum().reset_index()

    fig_pie = px.pie(
        vendas_regiao,
        values="Vendas",
        names="Região",
        title="Vendas por Região",
        hole=0.4,              # Donut (buraco no centro). 0 = pizza cheia
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    st.plotly_chart(fig_pie, use_container_width=True)

with col2:
    vendas_prod = df_f.groupby("Produto")["Vendas"].sum().reset_index()

    fig_donut = px.pie(
        vendas_prod,
        values="Vendas",
        names="Produto",
        title="Vendas por Produto",
        hole=0,
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    st.plotly_chart(fig_donut, use_container_width=True)

st.divider()

# ─────────────────────────────────────────────
# 4. SCATTER PLOT — px.scatter
# ─────────────────────────────────────────────
st.header("4. Dispersão — px.scatter")

fig_scatter = px.scatter(
    df_f,
    x="Vendas",
    y="Lucro",
    color="Produto",
    size="Qtd",             # Tamanho dos pontos proporcional à quantidade
    hover_data=["Região"],  # Dados extras no tooltip
    title="Relação entre Vendas, Lucro e Quantidade",
    trendline="ols"         # Linha de tendência (regressão linear)
)

fig_scatter.update_layout(height=450)
st.plotly_chart(fig_scatter, use_container_width=True)

st.divider()

# ─────────────────────────────────────────────
# 5. BOX PLOT — distribuição estatística
# ─────────────────────────────────────────────
st.header("5. Box Plot — px.box")

fig_box = px.box(
    df_f,
    x="Produto",
    y="Vendas",
    color="Produto",
    notched=True,     # Adiciona entalhe para comparar medianas
    title="Distribuição de Vendas por Produto"
)
st.plotly_chart(fig_box, use_container_width=True)

st.divider()

# ─────────────────────────────────────────────
# 6. HEATMAP — mapa de calor com go.Heatmap
# ─────────────────────────────────────────────
st.header("6. Heatmap — go.Heatmap")

# Cria matriz produto x região
pivot = df_f.pivot_table(values="Vendas", index="Produto", columns="Região", aggfunc="sum").fillna(0)

fig_heat = go.Figure(data=go.Heatmap(
    z=pivot.values,
    x=pivot.columns.tolist(),
    y=pivot.index.tolist(),
    colorscale="RdYlGn",        # Paleta: vermelho → amarelo → verde
    text=pivot.values,
    texttemplate="%{text:.0f}",  # Exibe valores dentro das células
))

fig_heat.update_layout(
    title="Heatmap: Vendas por Produto x Região",
    height=400
)

st.plotly_chart(fig_heat, use_container_width=True)

st.divider()

# ─────────────────────────────────────────────
# 7. SUBPLOTS — múltiplos gráficos em um
# ─────────────────────────────────────────────
st.header("7. Subplots — make_subplots")

fig_sub = make_subplots(
    rows=1, cols=2,                              # 1 linha, 2 colunas
    subplot_titles=("Vendas por Produto", "Lucro por Produto")
)

# Agrupamentos
vend_prod = df_f.groupby("Produto")["Vendas"].sum()
lucro_prod = df_f.groupby("Produto")["Lucro"].sum()

# Adiciona trace ao subplot 1 (linha 1, coluna 1)
fig_sub.add_trace(
    go.Bar(x=vend_prod.index, y=vend_prod.values, name="Vendas", marker_color="#636EFA"),
    row=1, col=1
)

# Adiciona trace ao subplot 2 (linha 1, coluna 2)
fig_sub.add_trace(
    go.Bar(x=lucro_prod.index, y=lucro_prod.values, name="Lucro", marker_color="#EF553B"),
    row=1, col=2
)

fig_sub.update_layout(height=400, showlegend=False, title_text="Comparativo Vendas x Lucro")
st.plotly_chart(fig_sub, use_container_width=True)
