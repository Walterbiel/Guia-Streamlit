# ============================================================
# 01_session_state.py — Gerenciando estado entre rerenders
# ============================================================
# Objetivo: Entender o st.session_state — o mecanismo do Streamlit
#   para persistir valores entre interações do usuário.
#
# CONCEITO FUNDAMENTAL:
#   O Streamlit re-executa o script INTEIRO a cada interação.
#   Sem session_state, variáveis perdem seus valores a cada clique.
#   Com session_state, valores persistem durante a sessão do usuário.
#
# Como executar:
#   streamlit run 03_interatividade/01_session_state.py
# ============================================================

import streamlit as st

st.set_page_config(page_title="Session State", page_icon="🧠", layout="centered")

st.title("🧠 Session State — Memória do App")

# ─────────────────────────────────────────────
# PROBLEMA SEM SESSION STATE
# ─────────────────────────────────────────────
st.header("❌ Problema: sem Session State")

st.code("""
contador = 0                    # Resetado a cada rerun!
if st.button("Incrementar"):
    contador += 1               # Nunca passa de 1
st.write(contador)              # Sempre mostra 0 ou 1
""", language="python")

st.warning("Sem session_state, o contador sempre volta para 0 a cada clique.")

st.divider()

# ─────────────────────────────────────────────
# SOLUÇÃO COM SESSION STATE
# ─────────────────────────────────────────────
st.header("✅ Solução: com Session State")

# Inicializa a chave se ainda não existir na sessão
# Padrão: verificar antes de atribuir para não resetar o valor
if "contador" not in st.session_state:
    st.session_state.contador = 0   # Define valor inicial

# Exibe o valor atual
st.metric("Contador atual", st.session_state.contador)

# Botões de controle
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("➕ Incrementar"):
        st.session_state.contador += 1   # Persiste entre reruns

with col2:
    if st.button("➖ Decrementar"):
        st.session_state.contador -= 1

with col3:
    if st.button("🔄 Resetar"):
        st.session_state.contador = 0

st.divider()

# ─────────────────────────────────────────────
# EXEMPLO PRÁTICO: CARRINHO DE COMPRAS
# ─────────────────────────────────────────────
st.header("🛒 Exemplo: Carrinho de Compras")

# Inicializa estrutura do carrinho
if "carrinho" not in st.session_state:
    st.session_state.carrinho = []  # Lista de itens

# Catálogo de produtos
catalogo = {
    "Notebook": 3500.00,
    "Monitor":  1200.00,
    "Teclado":   350.00,
    "Mouse":     150.00,
    "Headset":   450.00,
}

# Seleção e adição de produto
col_prod, col_add = st.columns([3, 1])

with col_prod:
    produto_escolhido = st.selectbox(
        "Selecione um produto:",
        options=list(catalogo.keys())
    )

with col_add:
    st.write("")  # Espaço para alinhar com o selectbox
    st.write("")
    if st.button("🛒 Adicionar"):
        # Adiciona dicionário com produto e preço à lista
        st.session_state.carrinho.append({
            "Produto": produto_escolhido,
            "Preço": catalogo[produto_escolhido]
        })
        st.success(f"**{produto_escolhido}** adicionado ao carrinho!")

# Exibe o carrinho atual
if st.session_state.carrinho:
    st.subheader("Itens no Carrinho:")

    import pandas as pd
    df_carrinho = pd.DataFrame(st.session_state.carrinho)
    st.dataframe(df_carrinho, use_container_width=True)

    total = df_carrinho["Preço"].sum()
    st.metric("Total", f"R$ {total:,.2f}")

    if st.button("🗑️ Limpar carrinho"):
        st.session_state.carrinho = []   # Reseta a lista
        st.rerun()                        # Força re-execução imediata
else:
    st.info("Carrinho vazio. Adicione produtos acima!")

st.divider()

# ─────────────────────────────────────────────
# INSPECIONANDO O SESSION STATE
# ─────────────────────────────────────────────
st.header("🔍 Inspecionar Session State")

with st.expander("Ver conteúdo completo do st.session_state"):
    # Exibe todas as chaves e valores da sessão atual
    st.write(dict(st.session_state))

st.divider()

# ─────────────────────────────────────────────
# SESSION STATE COM CALLBACKS
# Callback = função executada ANTES do rerun,
# quando um widget muda de valor.
# ─────────────────────────────────────────────
st.header("⚡ Session State com Callback")

def ao_mudar_nome():
    """Função chamada automaticamente quando o input muda."""
    # Lê o valor atual do widget pelo seu key
    novo_nome = st.session_state.input_nome
    st.session_state.historico_nomes = st.session_state.get("historico_nomes", [])
    if novo_nome and novo_nome not in st.session_state.historico_nomes:
        st.session_state.historico_nomes.append(novo_nome)

# Widget com key + on_change (callback)
st.text_input(
    "Digite seu nome (pressione Enter):",
    key="input_nome",              # Chave que cria st.session_state.input_nome
    on_change=ao_mudar_nome        # Callback executado ao mudar
)

if "historico_nomes" in st.session_state and st.session_state.historico_nomes:
    st.write("Histórico de nomes digitados:")
    for nome in st.session_state.historico_nomes:
        st.write(f"- {nome}")
