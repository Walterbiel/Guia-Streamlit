# Deploy no Streamlit Community Cloud

## O que é o Streamlit Community Cloud?

Plataforma **gratuita** da Streamlit para hospedar apps diretamente do seu repositório GitHub.
URL final: `https://seu-usuario-nome-do-app.streamlit.app`

---

## Pré-requisitos

- [ ] Conta no [GitHub](https://github.com)
- [ ] Conta no [Streamlit Community Cloud](https://streamlit.io/cloud)
- [ ] Repositório público no GitHub com o app
- [ ] Arquivo `requirements.txt` na raiz do repositório

---

## Passo a Passo

### 1. Prepare o repositório

```
meu-projeto/
├── app.py              ← arquivo principal do app
├── requirements.txt    ← dependências Python
└── dados/
    └── vendas.csv
```

### 2. Crie o requirements.txt

```txt
streamlit>=1.32.0
pandas>=2.0.0
plotly>=5.18.0
numpy>=1.26.0
```

> Use versões fixas ou mínimas para garantir reprodutibilidade.

### 3. Faça push para o GitHub

```bash
git init
git add .
git commit -m "feat: adiciona app streamlit"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/SEU-REPO.git
git push -u origin main
```

### 4. Deploy no Streamlit Cloud

1. Acesse [share.streamlit.io](https://share.streamlit.io)
2. Clique em **"New app"**
3. Selecione o repositório GitHub
4. Escolha o branch (normalmente `main`)
5. Informe o caminho do arquivo principal (ex: `app.py`)
6. Clique em **"Deploy!"**

### 5. Aguarde o build

O Streamlit Cloud irá:
1. Clonar seu repositório
2. Instalar as dependências do `requirements.txt`
3. Subir o servidor com seu app
4. Gerar uma URL pública

---

## Gerenciando Secrets (variáveis sensíveis)

Para senhas, tokens e chaves de API, **NUNCA** coloque no código.
Use o gerenciador de secrets do Streamlit Cloud:

### No Streamlit Cloud:
1. Acesse seu app → **Settings** → **Secrets**
2. Adicione no formato TOML:

```toml
DB_PASSWORD = "minha_senha_secreta"
API_KEY = "sk-abc123"

[database]
host = "db.example.com"
port = 5432
```

### No código Python:
```python
import streamlit as st

# Acessa o secret
senha = st.secrets["DB_PASSWORD"]
api_key = st.secrets["API_KEY"]

# Acessa seção aninhada
host = st.secrets["database"]["host"]
```

### Para desenvolvimento local:
Crie o arquivo `.streamlit/secrets.toml` (já está no `.gitignore`!):

```toml
DB_PASSWORD = "senha_local"
API_KEY = "chave_local"
```

---

## Configurações Avançadas (.streamlit/config.toml)

```toml
[theme]
primaryColor = "#FF4B4B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"

[server]
maxUploadSize = 200     # Tamanho máximo de upload em MB
enableXsrfProtection = true

[browser]
gatherUsageStats = false
```

---

## Limitações do Plano Gratuito

| Recurso | Limite |
|---------|--------|
| Apps simultâneos | 3 apps públicos |
| RAM por app | 1 GB |
| Armazenamento | Repositório GitHub |
| CPU | Compartilhada |
| Uptime | App dorme após 7 dias sem acesso |

---

## Reativando app dormindo

Se o app ficar inativo por 7 dias, entra em modo sleep.
Para reativar: basta acessar a URL e agudar o boot (~30 segundos).

---

## Alternativas de Deploy

### Docker (qualquer nuvem)
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

```bash
docker build -t meu-app .
docker run -p 8501:8501 meu-app
```

### Outras plataformas
- **Heroku**: `Procfile` + `runtime.txt`
- **Railway**: Deploy direto do GitHub
- **Render**: Deploy com Dockerfile ou requirements.txt
- **Azure App Service**: Container ou Python
- **AWS EC2**: Servidor com tmux/screen + nginx proxy
