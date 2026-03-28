# ============================================================
# 03_upload_arquivos.py — Upload e leitura de arquivos
# ============================================================
# Objetivo: Aprender a receber arquivos do usuário no Streamlit
#   usando st.file_uploader para CSV, Excel e imagens.
#
# Como executar:
#   streamlit run 03_interatividade/03_upload_arquivos.py
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image  # Pillow para imagens
import io

st.set_page_config(page_title="Upload de Arquivos", page_icon="📁", layout="wide")

st.title("📁 Upload e Leitura de Arquivos")

# ─────────────────────────────────────────────
# UPLOAD DE CSV
# ─────────────────────────────────────────────
st.header("1. Upload de CSV")

arquivo_csv = st.file_uploader(
    "Selecione um arquivo CSV:",
    type=["csv"],               # Tipos aceitos (lista de extensões)
    help="Arraste e solte ou clique para selecionar",
    key="upload_csv"
)

if arquivo_csv is not None:
    # arquivo_csv é um objeto BytesIO — use pd.read_csv diretamente
    df_csv = pd.read_csv(arquivo_csv)

    st.success(f"✅ Arquivo **{arquivo_csv.name}** carregado com sucesso!")

    col1, col2, col3 = st.columns(3)
    col1.metric("Linhas", f"{df_csv.shape[0]:,}")
    col2.metric("Colunas", df_csv.shape[1])
    col3.metric("Tamanho", f"{arquivo_csv.size / 1024:.1f} KB")

    with st.expander("📋 Visualizar dados", expanded=True):
        st.dataframe(df_csv, use_container_width=True, height=300)

    with st.expander("📊 Estatísticas descritivas"):
        st.dataframe(df_csv.describe(), use_container_width=True)

else:
    # Gera CSV de exemplo para o usuário baixar
    st.info("Nenhum arquivo carregado. Baixe um exemplo para testar:")
    df_exemplo = pd.DataFrame({
        "produto": ["Notebook", "Monitor", "Teclado"],
        "preco": [3500, 1200, 350],
        "qtd": [10, 25, 100]
    })
    st.download_button(
        "⬇️ Baixar CSV de exemplo",
        df_exemplo.to_csv(index=False).encode("utf-8"),
        "exemplo.csv",
        "text/csv"
    )

st.divider()

# ─────────────────────────────────────────────
# UPLOAD DE EXCEL
# ─────────────────────────────────────────────
st.header("2. Upload de Excel (.xlsx)")

arquivo_excel = st.file_uploader(
    "Selecione um arquivo Excel:",
    type=["xlsx", "xls"],
    key="upload_excel"
)

if arquivo_excel is not None:
    # Lê todas as abas do arquivo Excel
    xl = pd.ExcelFile(arquivo_excel)
    abas_disponiveis = xl.sheet_names   # Lista de nomes de abas

    st.success(f"✅ Excel **{arquivo_excel.name}** com {len(abas_disponiveis)} aba(s) detectada(s).")

    # Usuário escolhe qual aba visualizar
    aba_escolhida = st.selectbox("Selecione a aba:", abas_disponiveis)

    df_excel = pd.read_excel(arquivo_excel, sheet_name=aba_escolhida)
    st.dataframe(df_excel, use_container_width=True)

st.divider()

# ─────────────────────────────────────────────
# UPLOAD MÚLTIPLO
# ─────────────────────────────────────────────
st.header("3. Upload de Múltiplos Arquivos CSV")

arquivos_multiplos = st.file_uploader(
    "Selecione um ou mais arquivos CSV:",
    type=["csv"],
    accept_multiple_files=True,   # Permite múltiplos arquivos
    key="upload_multiplo"
)

if arquivos_multiplos:
    st.success(f"✅ {len(arquivos_multiplos)} arquivo(s) carregado(s)!")

    lista_dfs = []
    for arquivo in arquivos_multiplos:
        df_temp = pd.read_csv(arquivo)
        df_temp["__fonte__"] = arquivo.name   # Rastreia origem
        lista_dfs.append(df_temp)
        st.write(f"- **{arquivo.name}**: {df_temp.shape[0]} linhas, {df_temp.shape[1]-1} colunas")

    # Concatena todos os arquivos em um único DataFrame
    if st.button("🔗 Consolidar arquivos em um único DataFrame"):
        df_consolidado = pd.concat(lista_dfs, ignore_index=True)
        st.dataframe(df_consolidado, use_container_width=True)
        st.metric("Total de linhas consolidadas", len(df_consolidado))

st.divider()

# ─────────────────────────────────────────────
# UPLOAD DE IMAGEM
# ─────────────────────────────────────────────
st.header("4. Upload de Imagem")

arquivo_imagem = st.file_uploader(
    "Selecione uma imagem:",
    type=["png", "jpg", "jpeg", "gif", "webp"],
    key="upload_imagem"
)

if arquivo_imagem is not None:
    # Abre a imagem com Pillow
    imagem = Image.open(arquivo_imagem)

    col_img, col_info = st.columns([2, 1])

    with col_img:
        # Exibe a imagem no app
        st.image(
            imagem,
            caption=arquivo_imagem.name,
            use_container_width=True   # Ocupa largura da coluna
        )

    with col_info:
        st.subheader("Informações da Imagem")
        st.write(f"**Nome:** {arquivo_imagem.name}")
        st.write(f"**Tamanho:** {arquivo_imagem.size / 1024:.1f} KB")
        st.write(f"**Dimensões:** {imagem.size[0]}x{imagem.size[1]} px")
        st.write(f"**Modo:** {imagem.mode}")  # RGB, RGBA, L (grayscale), etc.

        # Opção de redimensionar
        nova_largura = st.number_input("Nova largura (px):", 50, 2000, imagem.size[0])
        if st.button("🔄 Redimensionar"):
            ratio = nova_largura / imagem.size[0]
            nova_altura = int(imagem.size[1] * ratio)
            imagem_redim = imagem.resize((nova_largura, nova_altura))
            st.image(imagem_redim, caption="Imagem redimensionada")
