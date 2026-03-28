# ============================================================
# app_principal.py — Ponto de entrada do app multipágina
# ============================================================
# Objetivo: Demonstrar a estrutura de apps multipágina.
#
# ESTRUTURA DE PASTAS PARA MULTIPÁGINA:
#   04_multipage/
#   ├── app_principal.py       ← Página inicial (Home)
#   └── pages/
#       ├── 1_📊_Dashboard.py
#       ├── 2_📋_Dados.py
#       └── 3_⚙️_Configuracoes.py
#
# Streamlit detecta automaticamente a pasta /pages/
# e cria o menu de navegação lateral.
#
# Como executar:
#   streamlit run 04_multipage/app_principal.py
# ============================================================

import streamlit as st

st.set_page_config(
    page_title="App Multipágina",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Página inicial — aparece quando nenhuma sub-página está selecionada
st.title("🏠 Home — App Multipágina")

st.markdown("""
## Bem-vindo ao exemplo de App Multipágina!

Use o menu lateral para navegar entre as páginas:

| Página | Descrição |
|--------|-----------|
| 📊 Dashboard | KPIs e gráficos de vendas |
| 📋 Dados | Tabela interativa com filtros |
| ⚙️ Configurações | Preferências persistidas |

---

### Como criar páginas:
1. Crie uma pasta chamada `pages/` na raiz do projeto
2. Adicione arquivos `.py` com o formato: `N_emoji_Nome.py`
3. O Streamlit detecta automaticamente e cria o menu

### Compartilhando dados entre páginas:
Use `st.session_state` para persistir dados entre as páginas.
""")

# Dados de sessão disponíveis em todas as páginas
if "usuario" not in st.session_state:
    st.session_state.usuario = ""

with st.sidebar:
    st.divider()
    nome = st.text_input("Seu nome:", st.session_state.usuario)
    if nome:
        st.session_state.usuario = nome
        st.success(f"Olá, **{nome}**!")
