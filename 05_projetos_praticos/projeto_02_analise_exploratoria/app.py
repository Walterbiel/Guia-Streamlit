# ============================================================
# PROJETO 02 — Análise Exploratória de Dados (EDA) Automática
# ============================================================
# Objetivo: App que recebe qualquer CSV e gera análise exploratória
#   automática com estatísticas, distribuições e correlações.
#
# Tecnologias: Streamlit + Pandas + Plotly + Matplotlib/Seaborn
#
# Como executar:
#   streamlit run 05_projetos_praticos/projeto_02_analise_exploratoria/app.py
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns
import io

st.set_page_config(
    page_title="EDA Automático",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Análise Exploratória Automática de Dados")
st.markdown("Carregue qualquer arquivo CSV e obtenha análise completa instantaneamente.")

# ─────────────────────────────────────────────
# CARREGAMENTO DE DADOS
# ─────────────────────────────────────────────
st.sidebar.header("📁 Fonte de Dados")

opcao = st.sidebar.radio(
    "Escolha a fonte:",
    ["Carregar CSV", "Usar dados de exemplo"]
)

@st.cache_data
def gerar_dados_exemplo():
    """Gera dataset fictício para demonstração."""
    np.random.seed(42)
    n = 300
    return pd.DataFrame({
        "idade":      np.random.randint(18, 65, n),
        "salario":    np.round(np.random.lognormal(8.5, 0.5, n), 2),
        "experiencia": np.random.randint(0, 30, n),
        "satisfacao": np.random.uniform(1, 10, n).round(1),
        "departamento": np.random.choice(["TI", "Vendas", "RH", "Financeiro", "Marketing"], n),
        "genero":     np.random.choice(["Masculino", "Feminino"], n),
        "remoto":     np.random.choice([True, False], n),
        "bonus":      np.round(np.random.uniform(0, 15000, n), 2),
    })

if opcao == "Carregar CSV":
    arquivo = st.sidebar.file_uploader("Selecione um CSV:", type=["csv"])

    if arquivo is None:
        st.info("Carregue um arquivo CSV na barra lateral para começar.")
        st.stop()

    separador = st.sidebar.selectbox("Separador:", [",", ";", "|", "\\t"])
    encoding = st.sidebar.selectbox("Encoding:", ["utf-8", "latin1", "cp1252"])

    df = pd.read_csv(arquivo, sep=separador, encoding=encoding)
else:
    df = gerar_dados_exemplo()
    st.sidebar.success("Dados de exemplo carregados!")

# ─────────────────────────────────────────────
# VISÃO GERAL DO DATASET
# ─────────────────────────────────────────────
st.header("1. Visão Geral do Dataset")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Linhas", f"{df.shape[0]:,}")
col2.metric("Colunas", df.shape[1])
col3.metric("Valores Nulos", f"{df.isnull().sum().sum():,}")
col4.metric("Duplicatas", f"{df.duplicated().sum():,}")

tab1, tab2, tab3 = st.tabs(["📋 Amostra", "📊 Tipos", "❌ Valores Nulos"])

with tab1:
    n_linhas = st.slider("Linhas para exibir:", 5, 50, 10)
    st.dataframe(df.head(n_linhas), use_container_width=True)

with tab2:
    # Resumo de tipos de colunas
    tipo_resumo = pd.DataFrame({
        "Coluna":     df.columns,
        "Tipo":       df.dtypes.values.astype(str),
        "Nulos":      df.isnull().sum().values,
        "% Nulos":    (df.isnull().mean() * 100).round(1).values,
        "Únicos":     df.nunique().values,
    })
    st.dataframe(tipo_resumo, use_container_width=True)

with tab3:
    nulos = df.isnull().sum()
    nulos = nulos[nulos > 0]
    if nulos.empty:
        st.success("Nenhum valor nulo encontrado!")
    else:
        fig_nulos = px.bar(
            x=nulos.index, y=nulos.values,
            labels={"x": "Coluna", "y": "Qtd. Nulos"},
            title="Valores Nulos por Coluna",
            color=nulos.values,
            color_continuous_scale="Reds"
        )
        st.plotly_chart(fig_nulos, use_container_width=True)

st.divider()

# ─────────────────────────────────────────────
# ANÁLISE DE COLUNAS NUMÉRICAS
# ─────────────────────────────────────────────
colunas_num = df.select_dtypes(include=[np.number]).columns.tolist()
colunas_cat = df.select_dtypes(include=["object", "bool", "category"]).columns.tolist()

if colunas_num:
    st.header("2. Análise de Variáveis Numéricas")

    # Estatísticas descritivas
    with st.expander("📊 Estatísticas Descritivas Completas"):
        st.dataframe(df[colunas_num].describe().T.round(2), use_container_width=True)

    # Seleção de coluna para análise univariada
    col_num_sel = st.selectbox("Selecione uma variável numérica:", colunas_num)

    col_hist, col_box = st.columns(2)

    with col_hist:
        # Histograma com curva KDE
        fig_hist = px.histogram(
            df, x=col_num_sel,
            nbins=30,
            marginal="box",        # Adiciona boxplot na margem
            title=f"Distribuição: {col_num_sel}",
            color_discrete_sequence=["#636EFA"]
        )
        st.plotly_chart(fig_hist, use_container_width=True)

    with col_box:
        # Boxplot por categoria (se houver colunas categóricas)
        if colunas_cat:
            col_cat_box = st.selectbox("Agrupar por:", ["(nenhum)"] + colunas_cat, key="box_cat")
            if col_cat_box != "(nenhum)":
                fig_box = px.box(df, x=col_cat_box, y=col_num_sel, color=col_cat_box,
                                 title=f"{col_num_sel} por {col_cat_box}")
            else:
                fig_box = px.box(df, y=col_num_sel, title=f"Boxplot: {col_num_sel}")
        else:
            fig_box = px.box(df, y=col_num_sel, title=f"Boxplot: {col_num_sel}")

        st.plotly_chart(fig_box, use_container_width=True)

    # Heatmap de correlação
    if len(colunas_num) >= 2:
        st.subheader("Matriz de Correlação")

        corr = df[colunas_num].corr()

        fig_corr = px.imshow(
            corr,
            text_auto=".2f",      # Exibe valores com 2 decimais
            color_continuous_scale="RdBu_r",
            color_continuous_midpoint=0,
            title="Correlação de Pearson entre Variáveis Numéricas",
            aspect="auto"
        )
        st.plotly_chart(fig_corr, use_container_width=True)

    st.divider()

# ─────────────────────────────────────────────
# ANÁLISE DE COLUNAS CATEGÓRICAS
# ─────────────────────────────────────────────
if colunas_cat:
    st.header("3. Análise de Variáveis Categóricas")

    col_cat_sel = st.selectbox("Selecione uma variável categórica:", colunas_cat)

    freq = df[col_cat_sel].value_counts().reset_index()
    freq.columns = [col_cat_sel, "contagem"]
    freq["percentual"] = (freq["contagem"] / len(df) * 100).round(1)

    col_bar2, col_pie2 = st.columns(2)

    with col_bar2:
        fig_freq = px.bar(
            freq,
            x=col_cat_sel, y="contagem",
            text="percentual",
            title=f"Frequência: {col_cat_sel}",
            labels={"contagem": "Frequência"},
            color="contagem",
            color_continuous_scale="Blues"
        )
        fig_freq.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig_freq.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig_freq, use_container_width=True)

    with col_pie2:
        fig_pie2 = px.pie(
            freq,
            values="contagem",
            names=col_cat_sel,
            title=f"Proporção: {col_cat_sel}",
            hole=0.35
        )
        st.plotly_chart(fig_pie2, use_container_width=True)

    # Análise cruzada: categórica x numérica
    if colunas_num:
        st.subheader("Análise Cruzada")
        col_num_cross = st.selectbox("Variável numérica para cruzar:", colunas_num, key="cross_num")

        media_por_cat = df.groupby(col_cat_sel)[col_num_cross].mean().reset_index()

        fig_cross = px.bar(
            media_por_cat.sort_values(col_num_cross, ascending=False),
            x=col_cat_sel, y=col_num_cross,
            title=f"Média de {col_num_cross} por {col_cat_sel}",
            color=col_num_cross,
            color_continuous_scale="Viridis",
            text_auto=".2f"
        )
        fig_cross.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig_cross, use_container_width=True)

st.divider()

# ─────────────────────────────────────────────
# SCATTER PLOT INTERATIVO
# ─────────────────────────────────────────────
if len(colunas_num) >= 2:
    st.header("4. Scatter Plot Interativo")

    c1, c2, c3 = st.columns(3)
    eixo_x = c1.selectbox("Eixo X:", colunas_num, index=0)
    eixo_y = c2.selectbox("Eixo Y:", colunas_num, index=min(1, len(colunas_num)-1))
    cor_col = c3.selectbox("Cor (opcional):", ["(nenhuma)"] + colunas_cat)

    fig_scat = px.scatter(
        df, x=eixo_x, y=eixo_y,
        color=None if cor_col == "(nenhuma)" else cor_col,
        trendline="ols",
        title=f"{eixo_x} vs {eixo_y}",
        opacity=0.6
    )
    st.plotly_chart(fig_scat, use_container_width=True)
