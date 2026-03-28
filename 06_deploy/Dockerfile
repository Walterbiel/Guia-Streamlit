# ============================================================
# Dockerfile — Container para deploy do app Streamlit
# ============================================================
# Build:  docker build -t streamlit-app .
# Run:    docker run -p 8501:8501 streamlit-app
# ============================================================

# Imagem base Python slim (menor que a completa)
FROM python:3.11-slim

# Define diretório de trabalho dentro do container
WORKDIR /app

# Copia apenas o requirements primeiro (aproveita cache de layers)
COPY requirements.txt .

# Instala dependências sem cache para manter imagem pequena
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo o restante do projeto
COPY . .

# Expõe a porta padrão do Streamlit
EXPOSE 8501

# Healthcheck para verificar se o app está respondendo
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health || exit 1

# Comando de inicialização do app
# --server.port: porta de escuta
# --server.address: aceita conexões externas (necessário no Docker)
# --server.headless: não abre navegador automaticamente
CMD ["streamlit", "run", "05_projetos_praticos/projeto_01_dashboard_vendas/app.py", \
     "--server.port=8501", \
     "--server.address=0.0.0.0", \
     "--server.headless=true"]
