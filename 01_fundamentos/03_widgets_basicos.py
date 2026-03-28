# ============================================================
# 03_widgets_basicos.py — Todos os widgets de entrada
# ============================================================
# Objetivo: Conhecer todos os widgets de interação do Streamlit:
#   botões, sliders, inputs de texto, selects, checkboxes,
#   radio buttons, date/time pickers e color picker.
#
# Como executar:
#   streamlit run 01_fundamentos/03_widgets_basicos.py
# ============================================================

import streamlit as st
from datetime import date, time

st.set_page_config(page_title="Widgets Básicos", page_icon="🎛️", layout="wide")

st.title("🎛️ Widgets de Entrada no Streamlit")
st.markdown("Todos os componentes de interação disponíveis nativamente.")

# ─────────────────────────────────────────────
# BOTÃO
# Retorna True apenas no frame em que foi clicado.
# ─────────────────────────────────────────────
st.header("1. Botão (st.button)")

if st.button("Clique aqui!", type="primary"):   # type: "primary" ou "secondary"
    st.success("Botão clicado com sucesso!")
else:
    st.info("Aguardando clique...")

st.divider()

# ─────────────────────────────────────────────
# CHECKBOX
# Retorna True/False conforme estado marcado.
# ─────────────────────────────────────────────
st.header("2. Checkbox (st.checkbox)")

aceitar_termos = st.checkbox("Aceito os termos de uso")   # Retorna bool

if aceitar_termos:
    st.success("Termos aceitos! Você pode continuar.")
else:
    st.warning("Você precisa aceitar os termos para continuar.")

st.divider()

# ─────────────────────────────────────────────
# RADIO BUTTON
# Seleção única entre opções visíveis.
# ─────────────────────────────────────────────
st.header("3. Radio Button (st.radio)")

nivel = st.radio(
    "Qual seu nível de experiência com Python?",   # Rótulo
    options=["Iniciante", "Intermediário", "Avançado"],  # Opções
    index=0,         # Índice da opção padrão (0 = primeira)
    horizontal=True  # Exibe opções na horizontal
)

st.write(f"Nível selecionado: **{nivel}**")

st.divider()

# ─────────────────────────────────────────────
# SELECTBOX — dropdown de seleção única
# ─────────────────────────────────────────────
st.header("4. Selectbox (st.selectbox)")

linguagem = st.selectbox(
    "Selecione sua linguagem favorita:",
    options=["Python", "SQL", "R", "Scala", "Julia"],
    index=0          # Opção padrão
)

st.write(f"Você escolheu: **{linguagem}**")

st.divider()

# ─────────────────────────────────────────────
# MULTISELECT — seleção múltipla com tags
# ─────────────────────────────────────────────
st.header("5. Multiselect (st.multiselect)")

ferramentas = st.multiselect(
    "Quais ferramentas você usa no dia a dia?",
    options=["Pandas", "Streamlit", "Plotly", "Scikit-learn", "PySpark", "SQL", "Airflow"],
    default=["Pandas", "Streamlit"]  # Valores marcados por padrão
)

st.write(f"Ferramentas selecionadas: {ferramentas}")
st.write(f"Total: **{len(ferramentas)}** ferramenta(s)")

st.divider()

# ─────────────────────────────────────────────
# SLIDER — valor numérico por arrasto
# ─────────────────────────────────────────────
st.header("6. Slider (st.slider)")

# Slider simples (valor único)
idade = st.slider(
    "Selecione sua idade:",
    min_value=18,    # Valor mínimo
    max_value=80,    # Valor máximo
    value=30,        # Valor inicial
    step=1           # Incremento
)
st.write(f"Idade: **{idade} anos**")

# Slider de intervalo (range)
faixa_salario = st.slider(
    "Faixa salarial desejada (R$):",
    min_value=2000,
    max_value=30000,
    value=(5000, 15000),  # Tupla = modo intervalo
    step=500,
    format="R$ %d"        # Formatação exibida
)
st.write(f"Faixa: **R$ {faixa_salario[0]:,}** até **R$ {faixa_salario[1]:,}**")

st.divider()

# ─────────────────────────────────────────────
# NUMBER INPUT — entrada numérica com stepper
# ─────────────────────────────────────────────
st.header("7. Number Input (st.number_input)")

quantidade = st.number_input(
    "Quantidade de registros:",
    min_value=1,
    max_value=10000,
    value=100,
    step=50,
    help="Use as setas ou digite diretamente"  # Tooltip de ajuda
)
st.write(f"Você selecionou: **{quantidade}** registros")

st.divider()

# ─────────────────────────────────────────────
# TEXT INPUT — campo de texto de linha única
# ─────────────────────────────────────────────
st.header("8. Text Input (st.text_input)")

nome = st.text_input(
    "Seu nome:",
    placeholder="Digite seu nome completo",   # Texto fantasma
    max_chars=50                              # Limite de caracteres
)

if nome:
    st.success(f"Olá, **{nome}**! Bem-vindo ao guia de Streamlit.")

st.divider()

# ─────────────────────────────────────────────
# TEXT AREA — campo de texto multilinha
# ─────────────────────────────────────────────
st.header("9. Text Area (st.text_area)")

descricao = st.text_area(
    "Descreva seu projeto:",
    placeholder="Escreva uma breve descrição...",
    height=150,    # Altura em pixels
    max_chars=500
)

if descricao:
    palavras = len(descricao.split())
    st.info(f"Texto com **{palavras} palavras** e **{len(descricao)} caracteres**")

st.divider()

# ─────────────────────────────────────────────
# DATE INPUT — seletor de data
# ─────────────────────────────────────────────
st.header("10. Date Input (st.date_input)")

data_inicio = st.date_input(
    "Data de início:",
    value=date(2024, 1, 1),         # Data padrão
    min_value=date(2020, 1, 1),     # Limite mínimo
    max_value=date.today(),          # Limite máximo = hoje
    format="DD/MM/YYYY"              # Formato de exibição
)
st.write(f"Data selecionada: **{data_inicio.strftime('%d/%m/%Y')}**")

st.divider()

# ─────────────────────────────────────────────
# TIME INPUT — seletor de horário
# ─────────────────────────────────────────────
st.header("11. Time Input (st.time_input)")

horario = st.time_input(
    "Horário de início:",
    value=time(9, 0),   # 09:00 como padrão
    step=900             # Incremento em segundos (900s = 15 min)
)
st.write(f"Horário selecionado: **{horario.strftime('%H:%M')}**")

st.divider()

# ─────────────────────────────────────────────
# COLOR PICKER — seletor de cor
# ─────────────────────────────────────────────
st.header("12. Color Picker (st.color_picker)")

cor = st.color_picker(
    "Escolha a cor do gráfico:",
    value="#FF4B4B"   # Cor padrão em hexadecimal
)
st.write(f"Cor selecionada: **{cor}**")
st.markdown(
    f"<div style='width:100px; height:40px; background:{cor}; border-radius:5px;'></div>",
    unsafe_allow_html=True
)

st.divider()

# ─────────────────────────────────────────────
# RESUMO DOS VALORES CAPTURADOS
# ─────────────────────────────────────────────
st.header("📋 Resumo dos Valores Capturados")

resumo = {
    "Nome": nome or "Não informado",
    "Nível": nivel,
    "Linguagem": linguagem,
    "Ferramentas": ", ".join(ferramentas) if ferramentas else "Nenhuma",
    "Idade": idade,
    "Quantidade": quantidade,
    "Data início": data_inicio.strftime('%d/%m/%Y'),
    "Horário": horario.strftime('%H:%M'),
    "Cor": cor
}

# st.json() exibe dicionários/listas como JSON formatado
st.json(resumo)
