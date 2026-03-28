# ============================================================
# 04_graficos_matplotlib.py — Matplotlib e Seaborn no Streamlit
# ============================================================
# Objetivo: Integrar Matplotlib e Seaborn ao Streamlit.
#   Matplotlib é ideal para gráficos altamente customizáveis.
#   Seaborn é ideal para análise estatística e estética elegante.
#
# Como executar:
#   streamlit run 02_dados_e_visualizacao/04_graficos_matplotlib.py
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

st.set_page_config(page_title="Matplotlib & Seaborn", page_icon="🎨", layout="wide")

st.title("🎨 Matplotlib e Seaborn no Streamlit")

# ─────────────────────────────────────────────
# DADOS
# ─────────────────────────────────────────────
np.random.seed(42)
n = 150

df = pd.DataFrame({
    "produto":  np.random.choice(["Notebook", "Monitor", "Teclado", "Mouse"], n),
    "regiao":   np.random.choice(["Norte", "Sul", "Leste", "Oeste"], n),
    "vendas":   np.random.randint(500, 30000, n),
    "lucro":    np.random.randint(50, 8000, n),
    "nota":     np.random.uniform(3.0, 5.0, n).round(1),
})

# Define estilo global do Seaborn
sns.set_theme(style="whitegrid", palette="Set2")

st.divider()

# ─────────────────────────────────────────────
# 1. GRÁFICO SIMPLES COM MATPLOTLIB
# st.pyplot(fig) renderiza qualquer Figure do matplotlib.
# ─────────────────────────────────────────────
st.header("1. Matplotlib — Barras por Produto")

# Cria a figure e o axes (eixo)
fig, ax = plt.subplots(figsize=(10, 5))  # Largura x Altura em polegadas

vendas_grupo = df.groupby("produto")["vendas"].sum().sort_values(ascending=False)

# Plota no eixo ax
bars = ax.bar(
    vendas_grupo.index,
    vendas_grupo.values,
    color=["#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4"]
)

# Adiciona valores sobre as barras
for bar in bars:
    ax.text(
        bar.get_x() + bar.get_width() / 2,  # Posição X (centro da barra)
        bar.get_height() + 500,               # Posição Y (topo + margem)
        f"R$ {bar.get_height():,.0f}",        # Texto formatado
        ha="center", va="bottom", fontsize=10
    )

# Customizações do eixo
ax.set_title("Total de Vendas por Produto", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Produto", fontsize=12)
ax.set_ylabel("Vendas (R$)", fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R$ {x:,.0f}"))
ax.set_ylim(0, vendas_grupo.max() * 1.2)   # Margem superior para os rótulos

plt.tight_layout()
st.pyplot(fig)      # Renderiza no Streamlit
plt.close(fig)      # IMPORTANTE: feche a figura para liberar memória

st.divider()

# ─────────────────────────────────────────────
# 2. MÚLTIPLOS SUBPLOTS COM MATPLOTLIB
# ─────────────────────────────────────────────
st.header("2. Matplotlib — Subplots (2x2)")

fig, axes = plt.subplots(2, 2, figsize=(12, 8))   # Grade 2x2 de gráficos
fig.suptitle("Painel de Análise Completa", fontsize=16, fontweight="bold")

# Subplot [0,0] — Histograma de vendas
axes[0, 0].hist(df["vendas"], bins=20, color="#4ECDC4", edgecolor="white")
axes[0, 0].set_title("Distribuição de Vendas")
axes[0, 0].set_xlabel("Vendas (R$)")

# Subplot [0,1] — Boxplot por produto
df.boxplot(column="vendas", by="produto", ax=axes[0, 1])
axes[0, 1].set_title("Vendas por Produto (Boxplot)")
axes[0, 1].set_xlabel("")
plt.sca(axes[0, 1])   # Define axes ativo para remover título automático

# Subplot [1,0] — Scatter Vendas x Lucro
axes[1, 0].scatter(df["vendas"], df["lucro"], alpha=0.5, color="#FF6B6B", s=30)
axes[1, 0].set_title("Vendas vs Lucro")
axes[1, 0].set_xlabel("Vendas (R$)")
axes[1, 0].set_ylabel("Lucro (R$)")

# Subplot [1,1] — Pizza de regiões
vendas_regiao = df.groupby("regiao")["vendas"].sum()
axes[1, 1].pie(
    vendas_regiao.values,
    labels=vendas_regiao.index,
    autopct="%1.1f%%",
    startangle=90
)
axes[1, 1].set_title("Participação por Região")

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.divider()

# ─────────────────────────────────────────────
# 3. SEABORN — HEATMAP DE CORRELAÇÃO
# ─────────────────────────────────────────────
st.header("3. Seaborn — Heatmap de Correlação")

fig, ax = plt.subplots(figsize=(6, 4))

# Calcula a matriz de correlação entre colunas numéricas
corr = df[["vendas", "lucro", "nota"]].corr()

sns.heatmap(
    corr,
    annot=True,        # Exibe valores nas células
    fmt=".2f",         # Formato com 2 casas decimais
    cmap="coolwarm",   # Paleta azul (negativo) → vermelho (positivo)
    center=0,          # Centraliza a escala de cor no 0
    square=True,       # Células quadradas
    linewidths=0.5,
    ax=ax
)

ax.set_title("Correlação entre Variáveis Numéricas", fontsize=13, fontweight="bold")
plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.divider()

# ─────────────────────────────────────────────
# 4. SEABORN — VIOLIN PLOT
# ─────────────────────────────────────────────
st.header("4. Seaborn — Violin Plot")

fig, ax = plt.subplots(figsize=(10, 5))

sns.violinplot(
    data=df,
    x="produto",
    y="vendas",
    palette="Set2",
    inner="box",   # Mostra boxplot interno: "box", "quartile", "point", None
    ax=ax
)

ax.set_title("Distribuição de Vendas por Produto", fontsize=13, fontweight="bold")
ax.set_xlabel("Produto")
ax.set_ylabel("Vendas (R$)")

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.divider()

# ─────────────────────────────────────────────
# 5. SEABORN — PAIRPLOT
# ─────────────────────────────────────────────
st.header("5. Seaborn — Pairplot")
st.caption("Exibe a relação entre todas as variáveis numéricas automaticamente.")

# pairplot retorna um PairGrid, não uma Figure — acesse com .fig
pairplot = sns.pairplot(
    df[["vendas", "lucro", "nota", "produto"]],
    hue="produto",           # Diferencia pontos por produto
    plot_kws={"alpha": 0.5}  # Transparência dos pontos
)

pairplot.fig.suptitle("Pairplot das Variáveis Numéricas", y=1.02, fontsize=14)
st.pyplot(pairplot.fig)
plt.close("all")
