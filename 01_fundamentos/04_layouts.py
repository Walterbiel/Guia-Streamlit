# ============================================================
# 04_layouts.py — Organização visual do app
# ============================================================
# Objetivo: Aprender a organizar a interface com:
#   colunas, tabs, expanders, containers, sidebar e empty
#
# Como executar:
#   streamlit run 01_fundamentos/04_layouts.py
# ============================================================

import streamlit as st
import time

st.set_page_config(page_title="Layouts", page_icon="🧩", layout="wide")

st.title("🧩 Layouts e Organização Visual")

# ─────────────────────────────────────────────
# SIDEBAR — barra lateral de navegação/filtros
# Tudo dentro de "with st.sidebar:" vai para a barra lateral.
# ─────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Painel de Controle")
    st.markdown("---")

    tema = st.selectbox("Tema do exemplo:", ["Colunas", "Tabs", "Expander", "Container"])
    st.markdown("---")
    st.caption("Guia Completo de Streamlit")
    st.caption("by Walter Gonzaga")

# ─────────────────────────────────────────────
# COLUNAS — divide a tela horizontalmente
# st.columns(N) retorna N objetos de coluna.
# ─────────────────────────────────────────────
st.header("1. Colunas (st.columns)")

# Colunas com tamanhos iguais
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Coluna 1")
    st.metric("Vendas", "R$ 125.000", "+12%")
    st.write("Conteúdo da primeira coluna.")

with col2:
    st.subheader("Coluna 2")
    st.metric("Clientes", "1.847", "+5%")
    st.write("Conteúdo da segunda coluna.")

with col3:
    st.subheader("Coluna 3")
    st.metric("Ticket Médio", "R$ 67,70", "-2%")
    st.write("Conteúdo da terceira coluna.")

st.markdown("---")

# Colunas com tamanhos proporcionais (2:1:1)
col_larga, col_media, col_pequena = st.columns([2, 1, 1])

with col_larga:
    st.info("Esta coluna ocupa o dobro do espaço das outras.")

with col_media:
    st.warning("Coluna média")

with col_pequena:
    st.error("Coluna pequena")

st.divider()

# ─────────────────────────────────────────────
# TABS — abas para organizar conteúdo temático
# ─────────────────────────────────────────────
st.header("2. Tabs (st.tabs)")

aba1, aba2, aba3 = st.tabs(["📊 Análise", "📋 Dados Brutos", "⚙️ Configurações"])

with aba1:
    st.subheader("Painel de Análise")
    st.write("Aqui você exibiria seus gráficos e visualizações.")
    col_a, col_b = st.columns(2)
    with col_a:
        st.metric("Receita Total", "R$ 2.1M", "+18%")
    with col_b:
        st.metric("Lucro Líquido", "R$ 420K", "+7%")

with aba2:
    st.subheader("Dados Brutos")
    st.write("Aqui você exibiria a tabela de dados original.")
    import pandas as pd
    # Dados fictícios para demonstração
    dados_demo = pd.DataFrame({
        "Produto": ["A", "B", "C", "D"],
        "Vendas": [1200, 980, 1540, 870],
        "Meta": [1000, 1000, 1500, 900]
    })
    st.dataframe(dados_demo, use_container_width=True)

with aba3:
    st.subheader("Configurações")
    st.write("Aqui você colocaria os filtros e controles.")
    st.slider("Período de análise (meses):", 1, 24, 12)
    st.multiselect("Regiões:", ["Norte", "Sul", "Leste", "Oeste"], default=["Norte", "Sul"])

st.divider()

# ─────────────────────────────────────────────
# EXPANDER — seção colapsável
# Ideal para conteúdo secundário ou ajuda.
# ─────────────────────────────────────────────
st.header("3. Expander (st.expander)")

with st.expander("📖 Clique para ver a explicação detalhada", expanded=False):
    st.markdown("""
    O `st.expander` é ideal para:
    - Ocultar informações de baixa prioridade
    - Mostrar documentação ou dicas de uso
    - Exibir logs de debug sem poluir a tela principal
    - Colocar filtros avançados
    """)
    st.code("with st.expander('Título'):\n    st.write('Conteúdo oculto')")

with st.expander("🔧 Configurações avançadas", expanded=False):
    st.number_input("Timeout (segundos):", 1, 60, 30)
    st.checkbox("Ativar modo debug")
    st.text_input("URL do servidor:", placeholder="https://api.exemplo.com")

st.divider()

# ─────────────────────────────────────────────
# CONTAINER — agrupamento lógico de elementos
# Permite organizar e atualizar blocos de UI.
# ─────────────────────────────────────────────
st.header("4. Container (st.container)")

container_info = st.container()   # Cria container vazio
container_grafico = st.container()

# Preenche o container_info (pode ser preenchido depois)
with container_info:
    st.subheader("Informações do Container")
    st.write("Containers agrupam elementos logicamente.")
    st.write("Você pode preenchê-los fora da ordem de criação.")

with container_grafico:
    st.subheader("Área do Gráfico")
    st.write("Aqui ficaria um gráfico Plotly ou Matplotlib.")

st.divider()

# ─────────────────────────────────────────────
# EMPTY — placeholder para atualização dinâmica
# Útil para progress bars, contadores e status.
# ─────────────────────────────────────────────
st.header("5. Empty (st.empty) — Atualização Dinâmica")

if st.button("▶️ Executar simulação de carregamento"):
    placeholder = st.empty()   # Reserva espaço na tela

    for i in range(1, 6):
        placeholder.info(f"⏳ Processando etapa {i} de 5...")  # Atualiza o mesmo espaço
        time.sleep(0.8)

    placeholder.success("✅ Processamento concluído!")  # Substitui pela mensagem final

st.divider()

# ─────────────────────────────────────────────
# PROGRESS BAR + SPINNER
# ─────────────────────────────────────────────
st.header("6. Progress Bar e Spinner")

if st.button("🔄 Simular processamento com barra"):
    barra = st.progress(0, text="Iniciando...")   # Barra de 0%

    for pct in range(0, 101, 10):
        barra.progress(pct, text=f"Carregando... {pct}%")
        time.sleep(0.2)

    st.success("Carregamento concluído!")

if st.button("⚙️ Simular tarefa com spinner"):
    with st.spinner("Processando dados..."):   # Mostra ícone girando
        time.sleep(3)
    st.success("Tarefa finalizada!")
