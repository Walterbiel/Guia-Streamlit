# ============================================================
# 02_texto_e_markdown.py — Exibindo texto e formatação
# ============================================================
# Objetivo: Aprender todos os elementos de texto do Streamlit:
#   st.title, st.header, st.subheader, st.text,
#   st.markdown, st.caption, st.code, st.latex
#
# Como executar:
#   streamlit run 01_fundamentos/02_texto_e_markdown.py
# ============================================================

import streamlit as st

st.set_page_config(page_title="Texto e Markdown", page_icon="📝", layout="wide")

# ─────────────────────────────────────────────
# HIERARQUIA DE TÍTULOS
# ─────────────────────────────────────────────
st.title("📝 Texto e Markdown no Streamlit")
st.header("1. Hierarquia de Títulos")

st.title("st.title() — Título principal")
st.header("st.header() — Cabeçalho de seção")
st.subheader("st.subheader() — Subcabeçalho")
st.text("st.text() — Texto monoespaçado, sem formatação")
st.caption("st.caption() — Texto pequeno, ideal para notas e fontes")

st.divider()

# ─────────────────────────────────────────────
# MARKDOWN COMPLETO
# st.markdown() suporta toda a sintaxe Markdown padrão.
# ─────────────────────────────────────────────
st.header("2. Markdown Completo")

st.markdown("""
### Formatação básica
- **Negrito** com `**texto**`
- *Itálico* com `*texto*`
- ~~Tachado~~ com `~~texto~~`
- `Código inline` com backtick

### Listas
1. Item ordenado 1
2. Item ordenado 2
   - Sub-item A
   - Sub-item B

### Links
[GitHub do Walter](https://github.com/Walterbiel)

### Tabela Markdown
| Coluna 1 | Coluna 2 | Coluna 3 |
|----------|----------|----------|
| Valor A  | Valor B  | Valor C  |
| Valor D  | Valor E  | Valor F  |

### Citação
> "Streamlit é a forma mais rápida de transformar dados em apps."
""")

st.divider()

# ─────────────────────────────────────────────
# MARKDOWN COM HTML (unsafe_allow_html)
# Por padrão, HTML é bloqueado por segurança.
# Ative apenas quando necessário e confiar no conteúdo.
# ─────────────────────────────────────────────
st.header("3. HTML Personalizado")

st.markdown(
    """
    <div style='background-color:#f0f2f6; padding:20px; border-radius:10px;'>
        <h4 style='color:#FF4B4B;'>Caixa customizada com HTML</h4>
        <p>Você pode usar HTML inline para estilizações avançadas.</p>
        <p><strong>Use com cuidado!</strong> Aceita qualquer HTML.</p>
    </div>
    """,
    unsafe_allow_html=True  # Habilita renderização de HTML
)

st.divider()

# ─────────────────────────────────────────────
# BLOCO DE CÓDIGO
# st.code() exibe código com syntax highlight.
# ─────────────────────────────────────────────
st.header("4. Exibindo Código")

# Exemplo de código Python com highlight
st.code("""
import streamlit as st
import pandas as pd

# Carrega um DataFrame
df = pd.read_csv("dados.csv")

# Exibe no app
st.dataframe(df)
""", language="python")  # Linguagem: python, sql, bash, json, etc.

# Código SQL como exemplo adicional
st.code("""
SELECT
    cliente,
    SUM(valor) AS total_vendas,
    COUNT(*) AS qtd_pedidos
FROM vendas
WHERE data >= '2024-01-01'
GROUP BY cliente
ORDER BY total_vendas DESC
LIMIT 10;
""", language="sql")

st.divider()

# ─────────────────────────────────────────────
# LATEX — Fórmulas matemáticas
# Útil para ciência de dados, estatística e ML.
# ─────────────────────────────────────────────
st.header("5. Fórmulas com LaTeX")

st.latex(r"""
    \bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i
""")  # Média aritmética

st.latex(r"""
    \sigma = \sqrt{\frac{\sum_{i=1}^{n}(x_i - \bar{x})^2}{n}}
""")  # Desvio padrão

st.latex(r"""
    y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \epsilon
""")  # Regressão linear

st.divider()

# ─────────────────────────────────────────────
# ALERTAS E MENSAGENS
# ─────────────────────────────────────────────
st.header("6. Alertas e Mensagens")

st.success("✅ Operação realizada com sucesso!")
st.info("ℹ️ Esta é uma informação importante.")
st.warning("⚠️ Atenção: verifique os dados antes de continuar.")
st.error("❌ Ocorreu um erro ao processar os dados.")

# Exceção formatada (útil para debug)
st.exception(ValueError("Exemplo de exceção exibida no app"))
