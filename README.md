# 📊 Guia Completo de Streamlit

> Aprenda a construir dashboards, apps de dados e interfaces web com Python puro — do básico ao deploy em produção.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32%2B-red?logo=streamlit)](https://streamlit.io)
[![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458?logo=pandas)](https://pandas.pydata.org)
[![Plotly](https://img.shields.io/badge/Plotly-5.18%2B-3F4F75?logo=plotly)](https://plotly.com)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 📋 Sumário

- [Visão Geral](#visão-geral)
- [Por que Streamlit?](#por-que-streamlit)
- [Arquitetura do Projeto](#arquitetura-do-projeto)
- [Estrutura de Pastas](#estrutura-de-pastas)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Pré-requisitos](#pré-requisitos)
- [Como Instalar](#como-instalar)
- [Como Executar](#como-executar)
- [Módulos do Guia](#módulos-do-guia)
- [Projetos Práticos](#projetos-práticos)
- [Boas Práticas](#boas-práticas)
- [Deploy](#deploy)
- [Possíveis Melhorias](#possíveis-melhorias)
- [Autor](#autor)

---

## Visão Geral

O **Streamlit** é o framework Python mais popular para criação de **apps de dados e dashboards interativos** sem precisar aprender HTML, CSS ou JavaScript.

Com Streamlit, você transforma um script Python simples em uma aplicação web completa em minutos. É usado por engenheiros de dados, cientistas de dados e analistas para criar:

- 📊 **Dashboards executivos** com KPIs e gráficos interativos
- 🔍 **Ferramentas de análise exploratória** de dados (EDA)
- 🤖 **Interfaces para modelos de Machine Learning**
- 📁 **Processadores de arquivos** (CSV, Excel, imagens)
- 🗺️ **Visualizações geoespaciais**

Este repositório é um **guia completo e progressivo**, organizado do básico ao avançado, com código comentado linha a linha e 3 projetos práticos reais.

---

## Por que Streamlit?

| Framework | Curva de Aprendizado | Python Nativo | Interatividade | Deploy |
|-----------|---------------------|---------------|----------------|--------|
| **Streamlit** | ⭐ Baixa | ✅ Sim | ✅ Alta | ✅ Fácil |
| Dash (Plotly) | ⭐⭐ Média | ✅ Sim | ✅ Alta | ⚠️ Médio |
| Flask + Jinja | ⭐⭐⭐ Alta | ⚠️ Parcial | ⚠️ Manual | ⚠️ Médio |
| Django | ⭐⭐⭐⭐ Alta | ⚠️ Parcial | ⚠️ Manual | ⚠️ Médio |

**Streamlit vence em:** velocidade de prototipagem, legibilidade do código e facilidade de deploy.

---

## Arquitetura do Projeto

```
Usuário
   │
   ▼
Streamlit App (Python)
   │
   ├── Widgets (st.button, st.slider, st.selectbox...)
   │       │
   │       └── Geram reruns automáticos
   │
   ├── Layout (st.columns, st.tabs, st.sidebar...)
   │
   ├── Dados (Pandas, NumPy, CSV, Excel, API)
   │       │
   │       └── @st.cache_data (evita reprocessamento)
   │
   ├── Visualização (Plotly, Matplotlib, Seaborn)
   │
   └── Deploy (Streamlit Cloud / Docker / Railway)
```

**Fluxo de execução do Streamlit:**
> Toda vez que o usuário interage com um widget, o script Python é **re-executado do início ao fim**. O `@st.cache_data` e o `st.session_state` são os mecanismos para evitar reprocessamento e manter estado entre execuções.

---

## Estrutura de Pastas

```
📦 streamlit-guia-completo/
│
├── 📁 01_fundamentos/               # Módulo 1: Base do Streamlit
│   ├── 01_hello_world.py            # Primeiro app, page_config, métricas
│   ├── 02_texto_e_markdown.py       # Títulos, markdown, LaTeX, alertas
│   ├── 03_widgets_basicos.py        # Todos os widgets de entrada
│   └── 04_layouts.py                # Colunas, tabs, expanders, sidebar
│
├── 📁 02_dados_e_visualizacao/      # Módulo 2: Dados e gráficos
│   ├── 01_pandas_dataframes.py      # st.dataframe, st.table, st.data_editor
│   ├── 02_graficos_nativos.py       # st.line_chart, bar_chart, map
│   ├── 03_graficos_plotly.py        # Plotly Express e Graph Objects
│   └── 04_graficos_matplotlib.py    # Matplotlib e Seaborn
│
├── 📁 03_interatividade/            # Módulo 3: Estado e performance
│   ├── 01_session_state.py          # Persistência entre reruns
│   ├── 02_cache_performance.py      # @cache_data e @cache_resource
│   └── 03_upload_arquivos.py        # Upload de CSV, Excel e imagens
│
├── 📁 04_multipage/                 # Módulo 4: Apps multipágina
│   ├── app_principal.py             # Ponto de entrada
│   └── 📁 pages/
│       ├── 1_📊_Dashboard.py
│       ├── 2_📋_Dados.py
│       └── 3_⚙️_Configuracoes.py
│
├── 📁 05_projetos_praticos/         # Módulo 5: Projetos reais
│   ├── 📁 projeto_01_dashboard_vendas/
│   │   ├── app.py                   # Dashboard executivo completo
│   │   ├── gerar_dados.py           # Script gerador de dados fictícios
│   │   └── 📁 dados/
│   │       └── vendas.csv
│   │
│   ├── 📁 projeto_02_analise_exploratoria/
│   │   └── app.py                   # EDA automático para qualquer CSV
│   │
│   └── 📁 projeto_03_ml_dashboard/
│       └── app.py                   # Dashboard interativo de ML
│
├── 📁 06_deploy/                    # Módulo 6: Deploy
│   ├── streamlit_cloud.md           # Guia completo de deploy
│   └── Dockerfile                   # Container Docker
│
├── 📁 .streamlit/
│   └── config.toml                  # Tema e configurações globais
│
├── requirements.txt                 # Dependências Python
├── .gitignore                       # Arquivos ignorados pelo Git
└── README.md                        # Este arquivo
```

---

## Tecnologias Utilizadas

| Tecnologia | Versão | Papel |
|------------|--------|-------|
| **Python** | 3.10+ | Linguagem base |
| **Streamlit** | 1.32+ | Framework de UI/dashboards |
| **Pandas** | 2.0+ | Manipulação de DataFrames |
| **NumPy** | 1.26+ | Operações numéricas |
| **Plotly** | 5.18+ | Gráficos interativos |
| **Matplotlib** | 3.8+ | Gráficos estáticos customizáveis |
| **Seaborn** | 0.13+ | Visualização estatística |
| **Scikit-learn** | 1.4+ | Modelos de Machine Learning |
| **Pillow** | 10.0+ | Manipulação de imagens |

---

## Pré-requisitos

- Python **3.10 ou superior**
- `pip` atualizado (`pip install --upgrade pip`)
- Git instalado

Verificar versão do Python:
```bash
python --version
```

---

## Como Instalar

### 1. Clone o repositório

```bash
git clone https://github.com/Walterbiel/streamlit-guia-completo.git
cd streamlit-guia-completo
```

### 2. Crie e ative um ambiente virtual (recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / macOS
python -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Gere os dados de exemplo (Projeto 01)

```bash
python 05_projetos_praticos/projeto_01_dashboard_vendas/gerar_dados.py
```

---

## Como Executar

### Executar qualquer módulo individualmente

```bash
streamlit run 01_fundamentos/01_hello_world.py
```

O app abrirá automaticamente em `http://localhost:8501`.

### Referência rápida de execução

| Módulo | Comando |
|--------|---------|
| Hello World | `streamlit run 01_fundamentos/01_hello_world.py` |
| Texto e Markdown | `streamlit run 01_fundamentos/02_texto_e_markdown.py` |
| Widgets Básicos | `streamlit run 01_fundamentos/03_widgets_basicos.py` |
| Layouts | `streamlit run 01_fundamentos/04_layouts.py` |
| DataFrames | `streamlit run 02_dados_e_visualizacao/01_pandas_dataframes.py` |
| Gráficos Nativos | `streamlit run 02_dados_e_visualizacao/02_graficos_nativos.py` |
| Plotly | `streamlit run 02_dados_e_visualizacao/03_graficos_plotly.py` |
| Matplotlib/Seaborn | `streamlit run 02_dados_e_visualizacao/04_graficos_matplotlib.py` |
| Session State | `streamlit run 03_interatividade/01_session_state.py` |
| Cache | `streamlit run 03_interatividade/02_cache_performance.py` |
| Upload | `streamlit run 03_interatividade/03_upload_arquivos.py` |
| Multipágina | `streamlit run 04_multipage/app_principal.py` |
| **Projeto 01** | `streamlit run 05_projetos_praticos/projeto_01_dashboard_vendas/app.py` |
| **Projeto 02** | `streamlit run 05_projetos_praticos/projeto_02_analise_exploratoria/app.py` |
| **Projeto 03** | `streamlit run 05_projetos_praticos/projeto_03_ml_dashboard/app.py` |

---

## Módulos do Guia

### Módulo 1 — Fundamentos

| Arquivo | O que você aprende |
|---------|-------------------|
| `01_hello_world.py` | `set_page_config`, `st.title`, `st.metric`, `st.balloons`, estrutura básica |
| `02_texto_e_markdown.py` | Hierarquia de títulos, Markdown, HTML, LaTeX, `st.code`, alertas |
| `03_widgets_basicos.py` | button, checkbox, radio, selectbox, multiselect, slider, number_input, text_input, text_area, date_input, time_input, color_picker |
| `04_layouts.py` | columns, tabs, expander, container, empty, progress, spinner, sidebar |

### Módulo 2 — Dados e Visualização

| Arquivo | O que você aprende |
|---------|-------------------|
| `01_pandas_dataframes.py` | `st.dataframe`, `st.table`, `st.data_editor`, `column_config`, filtros, `download_button` |
| `02_graficos_nativos.py` | `st.line_chart`, `bar_chart`, `area_chart`, `scatter_chart`, `st.map` |
| `03_graficos_plotly.py` | `px.bar`, `px.line`, `px.pie`, `px.scatter`, `px.box`, heatmap, subplots |
| `04_graficos_matplotlib.py` | `fig, ax = plt.subplots()`, `st.pyplot(fig)`, subplots 2x2, Seaborn heatmap, violin, pairplot |

### Módulo 3 — Interatividade

| Arquivo | O que você aprende |
|---------|-------------------|
| `01_session_state.py` | Conceito de rerun, `st.session_state`, callbacks, carrinho de compras |
| `02_cache_performance.py` | `@st.cache_data`, `@st.cache_resource`, TTL, limpeza de cache |
| `03_upload_arquivos.py` | `st.file_uploader`, CSV, Excel, imagens, upload múltiplo, Pillow |

### Módulo 4 — Multipágina

Estrutura de pasta `pages/` com navegação automática entre páginas usando `st.session_state` para compartilhar dados.

### Módulo 5 — Projetos Práticos

Ver seção abaixo.

### Módulo 6 — Deploy

- Deploy no **Streamlit Community Cloud** (gratuito)
- Gerenciamento de **secrets** (senhas, tokens)
- **Docker** para deploy em qualquer nuvem

---

## Projetos Práticos

### Projeto 01 — Dashboard de Vendas Executivo

**Tecnologias:** Streamlit + Pandas + Plotly

**Funcionalidades:**
- KPIs com receita total, lucro, ticket médio e quantidade de pedidos
- Filtros por período, produto, região e canal de venda
- Gráfico de linha mensal por produto
- Gráfico de pizza por região
- Ranking de vendedores (barras horizontais)
- Barras empilhadas por canal x produto
- Heatmap produto x região
- Exportação dos dados filtrados para CSV

```bash
streamlit run 05_projetos_praticos/projeto_01_dashboard_vendas/app.py
```

---

### Projeto 02 — Análise Exploratória Automática (EDA)

**Tecnologias:** Streamlit + Pandas + Plotly + Seaborn

**Funcionalidades:**
- Upload de qualquer CSV (ou dados de exemplo)
- Visão geral: shape, tipos, nulos, duplicatas
- Análise de variáveis numéricas: histograma, boxplot, correlação
- Análise de variáveis categóricas: frequência, pizza
- Análise cruzada: categórica x numérica
- Scatter plot interativo com linha de tendência

```bash
streamlit run 05_projetos_praticos/projeto_02_analise_exploratoria/app.py
```

---

### Projeto 03 — Dashboard de Machine Learning

**Tecnologias:** Streamlit + Scikit-learn + Plotly

**Funcionalidades:**
- Seleção de dataset (Iris, Wine, Breast Cancer)
- Seleção de algoritmo (Random Forest, Gradient Boosting, LR, SVM)
- Configuração de hiperparâmetros via sliders
- Cross-validation 5-fold
- Matriz de confusão interativa
- Feature importance / coeficientes
- Predição manual em tempo real com gauge de confiança

```bash
streamlit run 05_projetos_praticos/projeto_03_ml_dashboard/app.py
```

---

## Boas Práticas

### 1. Sempre use `@st.cache_data` para dados pesados

```python
@st.cache_data(ttl=600)  # Cache por 10 minutos
def carregar_dados():
    return pd.read_csv("grande_arquivo.csv")
```

### 2. Inicialize o session_state corretamente

```python
# CORRETO: verifica antes de atribuir
if "contador" not in st.session_state:
    st.session_state.contador = 0

# ERRADO: reseta o valor a cada rerun
st.session_state.contador = 0
```

### 3. Use `st.stop()` para parar o app condicionalmente

```python
if df.empty:
    st.warning("Nenhum dado encontrado.")
    st.stop()  # Para aqui, não executa o restante
```

### 4. Organize filtros na sidebar

```python
with st.sidebar:
    produto = st.selectbox("Produto:", options)
    regiao = st.multiselect("Região:", regioes)
```

### 5. Feche figuras Matplotlib para liberar memória

```python
fig, ax = plt.subplots()
ax.plot(...)
st.pyplot(fig)
plt.close(fig)  # IMPORTANTE!
```

### 6. Use `use_container_width=True` nos gráficos

```python
st.plotly_chart(fig, use_container_width=True)   # Responsivo
st.dataframe(df, use_container_width=True)
```

### 7. Nunca hardcode credenciais no código

```python
# ERRADO
conn = psycopg2.connect(password="minha_senha")

# CORRETO
conn = psycopg2.connect(password=st.secrets["DB_PASSWORD"])
```

---

## Deploy

### Streamlit Community Cloud (Gratuito)

1. Repositório público no GitHub com `requirements.txt`
2. Acesse [share.streamlit.io](https://share.streamlit.io)
3. Conecte o repositório → selecione o arquivo principal
4. Clique em **Deploy**

Guia completo: [`06_deploy/streamlit_cloud.md`](06_deploy/streamlit_cloud.md)

### Docker

```bash
docker build -t meu-app .
docker run -p 8501:8501 meu-app
```

Dockerfile: [`06_deploy/Dockerfile`](06_deploy/Dockerfile)

---

## Possíveis Melhorias

- [ ] Adicionar autenticação com `streamlit-authenticator`
- [ ] Integrar com banco de dados PostgreSQL via `sqlalchemy`
- [ ] Adicionar notificações em tempo real com `websockets`
- [ ] Criar tema dark personalizado
- [ ] Adicionar testes automatizados com `pytest` + `streamlit.testing`
- [ ] Implementar CI/CD com GitHub Actions
- [ ] Adicionar exemplos com `st.chat_message` (apps de IA)
- [ ] Criar dashboard com dados em tempo real via API

---

## Autor

**Walter Gonzaga**

| Canal | Link |
|-------|------|
| YouTube | [@gonzagadosdados](https://www.youtube.com/@gonzagadosdados) |
| Instagram | [@walter.codadados](https://www.instagram.com/walter.codadados) |
| LinkedIn | [walter-gonzaga](https://www.linkedin.com/in/walter-gonzaga) |
| GitHub | [Walterbiel](https://github.com/Walterbiel) |

---

> **"Streamlit transforma dados em histórias. Python transforma ideias em realidade."**

Se este repositório foi útil para você, deixa uma ⭐ no GitHub!
