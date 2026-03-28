# ============================================================
# 02_cache_performance.py — Cache e Performance no Streamlit
# ============================================================
# Objetivo: Aprender a usar @st.cache_data e @st.cache_resource
#   para evitar reprocessamentos desnecessários e acelerar o app.
#
# DIFERENÇA ENTRE OS DOIS:
#   @st.cache_data    → Para dados: DataFrames, listas, dicts, resultados de queries
#   @st.cache_resource → Para recursos: conexões BD, modelos ML, APIs, objetos pesados
#
# Como executar:
#   streamlit run 03_interatividade/02_cache_performance.py
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import time

st.set_page_config(page_title="Cache e Performance", page_icon="⚡", layout="centered")

st.title("⚡ Cache e Performance no Streamlit")

# ─────────────────────────────────────────────
# SEM CACHE — problema de performance
# ─────────────────────────────────────────────
st.header("❌ Sem Cache — Lento!")

st.code("""
def carregar_dados_lento():
    time.sleep(3)              # Simula leitura de BD
    return pd.read_csv("dados.csv")

# Executa TODA vez que o usuário interage com qualquer widget
df = carregar_dados_lento()
""", language="python")

st.warning("Sem cache, a função é chamada novamente a cada interação do usuário!")

st.divider()

# ─────────────────────────────────────────────
# @ST.CACHE_DATA — cache de dados
# Cacheia o retorno da função.
# Na segunda chamada com os mesmos argumentos, retorna do cache.
# ─────────────────────────────────────────────
st.header("✅ Com @st.cache_data — Rápido!")

@st.cache_data(
    ttl=600,           # Time To Live: cache expira após 600 segundos (10 min)
    max_entries=10,    # Máximo de entradas no cache
    show_spinner="Carregando dados..."   # Mensagem durante carregamento
)
def carregar_dados_cache(n_registros: int = 1000):
    """
    Simula o carregamento de dados de um banco ou arquivo.
    Parâmetro n_registros: controla o volume de dados.
    Cache separado para cada valor de n_registros.
    """
    time.sleep(2)   # Simula latência de rede ou I/O

    np.random.seed(42)
    return pd.DataFrame({
        "id":       range(1, n_registros + 1),
        "produto":  np.random.choice(["A", "B", "C", "D"], n_registros),
        "valor":    np.round(np.random.uniform(10, 500, n_registros), 2),
        "regiao":   np.random.choice(["Norte", "Sul", "Leste", "Oeste"], n_registros),
    })


# Controle de volume
n = st.slider("Quantidade de registros:", 100, 5000, 1000, step=100)

# Primeira chamada: demora (executa a função)
# Chamadas subsequentes com mesmo n: instantâneas (pega do cache)
inicio = time.time()
df = carregar_dados_cache(n)
duracao = time.time() - inicio

col1, col2, col3 = st.columns(3)
col1.metric("Registros", f"{len(df):,}")
col2.metric("Tempo de carregamento", f"{duracao:.3f}s")
col3.metric("Status", "Do cache!" if duracao < 0.1 else "Carregado agora")

st.dataframe(df.head(10), use_container_width=True)

# Botão para limpar o cache manualmente
if st.button("🗑️ Limpar cache de dados"):
    carregar_dados_cache.clear()   # Limpa cache desta função específica
    st.success("Cache limpo! Próxima chamada recarregará os dados.")

st.divider()

# ─────────────────────────────────────────────
# @ST.CACHE_RESOURCE — cache de recursos compartilhados
# Ideal para: conexão de BD, modelo ML, cliente de API
# NÃO faz cópia dos dados — compartilha a mesma instância
# ─────────────────────────────────────────────
st.header("🔌 @st.cache_resource — Recursos Compartilhados")

@st.cache_resource(show_spinner="Inicializando modelo...")
def inicializar_modelo():
    """
    Simula o carregamento de um modelo de ML pesado.
    Executado UMA VEZ durante toda a vida do servidor.
    Todos os usuários compartilham o mesmo objeto.
    """
    time.sleep(3)   # Simula carregamento de modelo (ex: 300MB de pesos)

    # Retorna objeto fictício representando um modelo
    return {
        "nome": "RandomForestClassifier",
        "versao": "1.0.0",
        "features": ["valor", "regiao", "produto"],
        "accuracy": 0.94
    }

# Carrega o modelo (só executa na primeira vez)
modelo = inicializar_modelo()

st.success("✅ Modelo carregado e pronto para usar!")
st.json(modelo)

# Limpar cache_resource
if st.button("🔄 Reinicializar modelo"):
    st.cache_resource.clear()   # Limpa TODOS os cache_resource
    st.warning("Recursos limpos. Recarregue a página para reinicializar.")

st.divider()

# ─────────────────────────────────────────────
# COMPARAÇÃO PRÁTICA
# ─────────────────────────────────────────────
st.header("📋 Resumo: cache_data vs cache_resource")

comparacao = pd.DataFrame({
    "Característica":  [
        "Tipo de retorno",
        "Cópia dos dados",
        "Thread-safe",
        "Uso típico",
        "TTL (expiração)",
        "Limpeza"
    ],
    "@st.cache_data": [
        "DataFrames, listas, dicts",
        "Sim (seguro para mutação)",
        "Sim",
        "Resultados de queries, CSV, APIs",
        "Suporta ttl=N segundos",
        ".clear() ou st.cache_data.clear()"
    ],
    "@st.cache_resource": [
        "Conexões, modelos, objetos",
        "Não (compartilha instância)",
        "Cuidado com estado mutável",
        "Conexão BD, modelo ML, cliente API",
        "Não suporta TTL nativo",
        "st.cache_resource.clear()"
    ]
})

st.table(comparacao)
