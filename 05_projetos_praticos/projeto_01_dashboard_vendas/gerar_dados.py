# ============================================================
# gerar_dados.py — Gerador de dados fictícios de vendas
# ============================================================
# Execute este script UMA VEZ para criar o arquivo vendas.csv
#   python 05_projetos_praticos/projeto_01_dashboard_vendas/gerar_dados.py
# ============================================================

import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)
n = 500

# Cria pasta de dados se não existir
pasta = Path(__file__).parent / "dados"
pasta.mkdir(exist_ok=True)

# Gera dataset de vendas
df = pd.DataFrame({
    "data":       pd.date_range("2023-01-01", periods=n, freq="D"),
    "produto":    np.random.choice(["Notebook", "Monitor", "Teclado", "Mouse", "Headset", "Webcam"], n),
    "categoria":  np.random.choice(["Hardware", "Periférico", "Acessório"], n),
    "regiao":     np.random.choice(["Norte", "Sul", "Leste", "Oeste", "Centro"], n),
    "vendedor":   np.random.choice(["Ana Silva", "Bruno Costa", "Carlos Lima", "Diana Rocha", "Eduardo Neto"], n),
    "canal":      np.random.choice(["Online", "Loja Física", "Revendedor"], n),
    "quantidade": np.random.randint(1, 30, n),
    "preco_unit": np.round(np.random.uniform(50, 3500, n), 2),
    "desconto":   np.round(np.random.uniform(0, 0.3, n), 2),   # 0% a 30%
})

# Calcula colunas derivadas
df["valor_bruto"] = df["quantidade"] * df["preco_unit"]
df["valor_desconto"] = df["valor_bruto"] * df["desconto"]
df["valor_liquido"] = df["valor_bruto"] - df["valor_desconto"]
df["lucro"] = df["valor_liquido"] * np.random.uniform(0.1, 0.4, n).round(2)
df["mes"] = df["data"].dt.to_period("M").astype(str)
df["trimestre"] = df["data"].dt.to_period("Q").astype(str)

# Salva CSV
caminho = pasta / "vendas.csv"
df.to_csv(caminho, index=False)
print(f"✅ Arquivo gerado: {caminho}")
print(f"   {len(df)} registros | {df.shape[1]} colunas")
