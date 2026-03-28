# ============================================================
# 01_pandas_dataframes.py — Exibindo dados com Pandas
# ============================================================
# Objetivo: Aprender a exibir e interagir com DataFrames no Streamlit:
#   st.dataframe, st.table, st.data_editor, st.metric
#
# Como executar:
#   streamlit run 02_dados_e_visualizacao/01_pandas_dataframes.py
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="DataFrames", page_icon="📊", layout="wide")

st.title("📊 Exibindo Dados com Pandas")

# ─────────────────────────────────────────────
# GERAÇÃO DE DADOS FICTÍCIOS
# Criamos um DataFrame realista para demonstração.
# ─────────────────────────────────────────────

# Semente aleatória para reprodutibilidade
np.random.seed(42)

# Cria 50 registros de vendas fictícios
n = 50
df_vendas = pd.DataFrame({
    "Data":       pd.date_range("2024-01-01", periods=n, freq="W"),
    "Produto":    np.random.choice(["Notebook", "Monitor", "Teclado", "Mouse", "Headset"], n),
    "Categoria":  np.random.choice(["Hardware", "Periférico"], n),
    "Região":     np.random.choice(["Norte", "Sul", "Leste", "Oeste", "Centro"], n),
    "Vendedor":   np.random.choice(["Ana", "Bruno", "Carlos", "Diana", "Eduardo"], n),
    "Quantidade": np.random.randint(1, 20, n),
    "Preço Unit": np.round(np.random.uniform(50, 2000, n), 2),
})

# Calcula coluna derivada
df_vendas["Total"] = df_vendas["Quantidade"] * df_vendas["Preço Unit"]

# ─────────────────────────────────────────────
# FILTROS NA SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.header("🔍 Filtros")

    # Filtro de produto
    produtos = ["Todos"] + sorted(df_vendas["Produto"].unique().tolist())
    produto_sel = st.selectbox("Produto:", produtos)

    # Filtro de região
    regioes = ["Todas"] + sorted(df_vendas["Região"].unique().tolist())
    regiao_sel = st.multiselect("Região:", df_vendas["Região"].unique(), default=df_vendas["Região"].unique())

    # Filtro de intervalo de valores
    valor_min, valor_max = st.slider(
        "Total da venda (R$):",
        float(df_vendas["Total"].min()),
        float(df_vendas["Total"].max()),
        (float(df_vendas["Total"].min()), float(df_vendas["Total"].max()))
    )

# Aplica filtros ao DataFrame
df_filtrado = df_vendas.copy()

if produto_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["Produto"] == produto_sel]

if regiao_sel:
    df_filtrado = df_filtrado[df_filtrado["Região"].isin(regiao_sel)]

df_filtrado = df_filtrado[
    (df_filtrado["Total"] >= valor_min) &
    (df_filtrado["Total"] <= valor_max)
]

# ─────────────────────────────────────────────
# KPIs RESUMIDOS
# ─────────────────────────────────────────────
st.header("📈 KPIs do Período")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.metric("Total de Vendas", f"R$ {df_filtrado['Total'].sum():,.2f}")
with kpi2:
    st.metric("Qtd de Registros", len(df_filtrado))
with kpi3:
    st.metric("Ticket Médio", f"R$ {df_filtrado['Total'].mean():,.2f}")
with kpi4:
    st.metric("Maior Venda", f"R$ {df_filtrado['Total'].max():,.2f}")

st.divider()

# ─────────────────────────────────────────────
# ST.DATAFRAME — tabela interativa (scrollable, sortable)
# É o componente mais usado para exibir DataFrames.
# ─────────────────────────────────────────────
st.header("1. st.dataframe — Tabela Interativa")
st.caption("Clique nas colunas para ordenar. Você pode redimensionar colunas.")

st.dataframe(
    df_filtrado,
    use_container_width=True,   # Ocupa toda a largura disponível
    height=300,                  # Altura fixa com scroll
    column_config={
        # Personaliza como cada coluna é exibida
        "Data": st.column_config.DateColumn("Data", format="DD/MM/YYYY"),
        "Preço Unit": st.column_config.NumberColumn("Preço Unit", format="R$ %.2f"),
        "Total": st.column_config.NumberColumn("Total", format="R$ %.2f"),
        "Quantidade": st.column_config.NumberColumn("Qtd"),
    }
)

st.divider()

# ─────────────────────────────────────────────
# ST.TABLE — tabela estática (sem interação)
# Boa para tabelas pequenas e resumos.
# ─────────────────────────────────────────────
st.header("2. st.table — Tabela Estática")
st.caption("Sem scroll, sem ordenação. Mostra todos os dados de uma vez.")

# Resumo agrupado por produto
tabela_resumo = (
    df_filtrado
    .groupby("Produto")
    .agg(
        Vendas=("Total", "sum"),
        Qtd=("Quantidade", "sum"),
        Media=("Total", "mean")
    )
    .round(2)
    .sort_values("Vendas", ascending=False)
    .reset_index()
)

st.table(tabela_resumo)

st.divider()

# ─────────────────────────────────────────────
# ST.DATA_EDITOR — tabela editável pelo usuário
# O usuário pode modificar os dados diretamente.
# ─────────────────────────────────────────────
st.header("3. st.data_editor — Tabela Editável")
st.caption("Você pode editar as células diretamente. Os valores atualizados ficam disponíveis.")

df_editavel = df_vendas[["Produto", "Quantidade", "Preço Unit"]].head(8).copy()

df_editado = st.data_editor(
    df_editavel,
    num_rows="dynamic",   # "dynamic" permite adicionar/remover linhas
    use_container_width=True,
    column_config={
        "Preço Unit": st.column_config.NumberColumn(format="R$ %.2f", min_value=0)
    }
)

# Recalcula o total com os valores editados
df_editado["Total Calculado"] = df_editado["Quantidade"] * df_editado["Preço Unit"]
st.write("**Total após edição:**", f"R$ {df_editado['Total Calculado'].sum():,.2f}")

st.divider()

# ─────────────────────────────────────────────
# DOWNLOAD DO DATAFRAME
# Permite ao usuário baixar os dados filtrados.
# ─────────────────────────────────────────────
st.header("4. Download dos Dados")

# Converte para CSV em memória
csv = df_filtrado.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Baixar dados filtrados (CSV)",
    data=csv,
    file_name="vendas_filtradas.csv",
    mime="text/csv"    # Tipo MIME do arquivo
)
