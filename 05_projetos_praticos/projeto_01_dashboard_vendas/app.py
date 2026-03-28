# ============================================================
# PROJETO 01 — Dashboard de Vendas Completo
# ============================================================
# Objetivo: Dashboard executivo com KPIs, gráficos interativos,
#   filtros avançados e exportação de dados.
#
# Tecnologias: Streamlit + Pandas + Plotly
#
# Como executar:
#   streamlit run 05_projetos_praticos/projeto_01_dashboard_vendas/app.py
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ─────────────────────────────────────────────
# CONFIGURAÇÃO DA PÁGINA
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Dashboard de Vendas",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
# CSS CUSTOMIZADO — Estilização do dashboard
# ─────────────────────────────────────────────
st.markdown("""
<style>
    /* Remove padding padrão do bloco principal */
    .block-container { padding-top: 1rem; }

    /* Estilo dos cards de KPI */
    div[data-testid="metric-container"] {
        background-color: #F0F2F6;
        border: 1px solid #D0D0D0;
        padding: 15px;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# CARREGAMENTO DE DADOS COM CACHE
# ─────────────────────────────────────────────
@st.cache_data(ttl=300)
def carregar_dados():
    """Carrega e preprocessa os dados de vendas."""
    caminho = Path(__file__).parent / "dados" / "vendas.csv"
    df = pd.read_csv(caminho, parse_dates=["data"])
    return df

df = carregar_dados()

# ─────────────────────────────────────────────
# CABEÇALHO
# ─────────────────────────────────────────────
st.title("📊 Dashboard de Vendas — 2023/2024")
st.markdown("Análise executiva de performance comercial por produto, região e vendedor.")

# ─────────────────────────────────────────────
# SIDEBAR — FILTROS
# ─────────────────────────────────────────────
with st.sidebar:
    st.header("🔍 Filtros")
    st.markdown("---")

    # Filtro de período
    data_min = df["data"].min().date()
    data_max = df["data"].max().date()
    periodo = st.date_input(
        "Período:",
        value=(data_min, data_max),
        min_value=data_min,
        max_value=data_max
    )

    st.markdown("---")

    # Filtro de produto
    produtos = st.multiselect(
        "Produto:",
        options=sorted(df["produto"].unique()),
        default=sorted(df["produto"].unique())
    )

    # Filtro de região
    regioes = st.multiselect(
        "Região:",
        options=sorted(df["regiao"].unique()),
        default=sorted(df["regiao"].unique())
    )

    # Filtro de canal
    canais = st.multiselect(
        "Canal de Venda:",
        options=sorted(df["canal"].unique()),
        default=sorted(df["canal"].unique())
    )

    st.markdown("---")

    # Botão de reset
    if st.button("🔄 Limpar filtros"):
        st.rerun()

    st.caption("Dashboard desenvolvido com Streamlit + Plotly")

# ─────────────────────────────────────────────
# APLICAÇÃO DOS FILTROS
# ─────────────────────────────────────────────
# Proteção para quando o usuário seleciona apenas uma data
if len(periodo) == 2:
    data_inicio, data_fim = periodo
else:
    data_inicio = data_fim = periodo[0]

df_f = df[
    (df["data"].dt.date >= data_inicio) &
    (df["data"].dt.date <= data_fim) &
    (df["produto"].isin(produtos)) &
    (df["regiao"].isin(regioes)) &
    (df["canal"].isin(canais))
]

# ─────────────────────────────────────────────
# ALERTA SE FILTROS REMOVERAM TODOS OS DADOS
# ─────────────────────────────────────────────
if df_f.empty:
    st.warning("Nenhum dado encontrado com os filtros selecionados. Ajuste os filtros.")
    st.stop()   # Para a execução do app aqui

# ─────────────────────────────────────────────
# SEÇÃO 1 — KPIs PRINCIPAIS
# ─────────────────────────────────────────────
st.subheader("📈 KPIs Principais")

kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

# Calcula variações em relação à metade anterior do período
total_vendas = df_f["valor_liquido"].sum()
total_lucro = df_f["lucro"].sum()
ticket_medio = df_f["valor_liquido"].mean()
qtd_pedidos = len(df_f)
margem = (total_lucro / total_vendas * 100) if total_vendas > 0 else 0

kpi1.metric("💰 Receita Total",      f"R$ {total_vendas:,.0f}")
kpi2.metric("📈 Lucro Total",        f"R$ {total_lucro:,.0f}")
kpi3.metric("🎯 Ticket Médio",       f"R$ {ticket_medio:,.2f}")
kpi4.metric("📦 Qtd. Pedidos",       f"{qtd_pedidos:,}")
kpi5.metric("📊 Margem de Lucro",    f"{margem:.1f}%")

st.divider()

# ─────────────────────────────────────────────
# SEÇÃO 2 — GRÁFICOS PRINCIPAIS
# ─────────────────────────────────────────────
col_esq, col_dir = st.columns([3, 2])

with col_esq:
    # Gráfico de linha: evolução mensal de vendas
    vendas_mensais = (
        df_f.groupby(["mes", "produto"])["valor_liquido"]
        .sum()
        .reset_index()
    )

    fig_linha = px.line(
        vendas_mensais,
        x="mes", y="valor_liquido",
        color="produto",
        title="Evolução Mensal de Vendas por Produto",
        labels={"valor_liquido": "Receita (R$)", "mes": "Mês"},
        markers=True
    )
    fig_linha.update_layout(height=400, legend_title="Produto")
    st.plotly_chart(fig_linha, use_container_width=True)

with col_dir:
    # Gráfico de rosca: participação por região
    vendas_regiao = df_f.groupby("regiao")["valor_liquido"].sum().reset_index()

    fig_rosca = px.pie(
        vendas_regiao,
        values="valor_liquido",
        names="regiao",
        title="Participação de Receita por Região",
        hole=0.45,
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig_rosca.update_layout(height=400)
    st.plotly_chart(fig_rosca, use_container_width=True)

st.divider()

# ─────────────────────────────────────────────
# SEÇÃO 3 — ANÁLISE POR VENDEDOR E CANAL
# ─────────────────────────────────────────────
col_a, col_b = st.columns(2)

with col_a:
    # Barras horizontais: top vendedores
    rank_vendedor = (
        df_f.groupby("vendedor")["valor_liquido"]
        .sum()
        .sort_values(ascending=True)
        .reset_index()
    )

    fig_vendedor = px.bar(
        rank_vendedor,
        x="valor_liquido", y="vendedor",
        orientation="h",         # Barras horizontais
        title="Ranking de Vendedores",
        labels={"valor_liquido": "Receita (R$)", "vendedor": ""},
        color="valor_liquido",
        color_continuous_scale="Blues"
    )
    fig_vendedor.update_layout(height=350, coloraxis_showscale=False)
    st.plotly_chart(fig_vendedor, use_container_width=True)

with col_b:
    # Gráfico de barras empilhadas: canal por produto
    canal_produto = (
        df_f.groupby(["canal", "produto"])["valor_liquido"]
        .sum()
        .reset_index()
    )

    fig_canal = px.bar(
        canal_produto,
        x="canal", y="valor_liquido",
        color="produto",
        title="Receita por Canal e Produto",
        labels={"valor_liquido": "Receita (R$)", "canal": "Canal"},
        barmode="stack"          # "stack" = empilhado | "group" = agrupado
    )
    fig_canal.update_layout(height=350)
    st.plotly_chart(fig_canal, use_container_width=True)

st.divider()

# ─────────────────────────────────────────────
# SEÇÃO 4 — HEATMAP PRODUTO x REGIÃO
# ─────────────────────────────────────────────
st.subheader("🗺️ Heatmap: Receita por Produto x Região")

pivot = df_f.pivot_table(
    values="valor_liquido",
    index="produto",
    columns="regiao",
    aggfunc="sum",
    fill_value=0
).round(0)

fig_heat = go.Figure(data=go.Heatmap(
    z=pivot.values,
    x=pivot.columns.tolist(),
    y=pivot.index.tolist(),
    colorscale="YlOrRd",
    text=pivot.values,
    texttemplate="R$ %{text:,.0f}",
    textfont={"size": 10}
))
fig_heat.update_layout(height=350, title="")
st.plotly_chart(fig_heat, use_container_width=True)

st.divider()

# ─────────────────────────────────────────────
# SEÇÃO 5 — TABELA DE DADOS FILTRADOS
# ─────────────────────────────────────────────
with st.expander("📋 Ver dados filtrados completos"):
    st.write(f"**{len(df_f)} registros** encontrados")
    st.dataframe(
        df_f.sort_values("data", ascending=False),
        use_container_width=True,
        height=350,
        column_config={
            "data": st.column_config.DateColumn("Data", format="DD/MM/YYYY"),
            "valor_liquido": st.column_config.NumberColumn("Receita", format="R$ %.2f"),
            "lucro": st.column_config.NumberColumn("Lucro", format="R$ %.2f"),
            "preco_unit": st.column_config.NumberColumn("Preço Unit.", format="R$ %.2f"),
            "desconto": st.column_config.NumberColumn("Desconto", format="%.0f%%"),
        }
    )

    # Exportação
    csv = df_f.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Exportar dados filtrados (CSV)", csv, "vendas_dashboard.csv", "text/csv")
