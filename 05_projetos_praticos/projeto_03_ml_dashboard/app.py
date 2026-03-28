# ============================================================
# PROJETO 03 — Dashboard de Machine Learning
# ============================================================
# Objetivo: App interativo que treina modelos de classificação/regressão
#   e exibe métricas, feature importance e predições em tempo real.
#
# Tecnologias: Streamlit + Scikit-learn + Plotly + Pandas
#
# Como executar:
#   streamlit run 05_projetos_praticos/projeto_03_ml_dashboard/app.py
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from sklearn.datasets import load_iris, load_wine, load_breast_cancer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score, classification_report,
    confusion_matrix, roc_curve, auc
)

st.set_page_config(
    page_title="ML Dashboard",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Dashboard de Machine Learning")
st.markdown("Treine, avalie e compare modelos de classificação interativamente.")

# ─────────────────────────────────────────────
# SIDEBAR — Configurações do Experimento
# ─────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Configurações")
    st.markdown("---")

    # Dataset
    dataset_nome = st.selectbox(
        "Dataset:",
        ["Iris (flores)", "Wine (vinhos)", "Breast Cancer (diagnóstico)"]
    )

    st.markdown("---")

    # Modelo
    modelo_nome = st.selectbox(
        "Algoritmo:",
        ["Random Forest", "Gradient Boosting", "Logistic Regression", "SVM"]
    )

    st.markdown("---")

    # Hiperparâmetros dinâmicos por modelo
    st.subheader("Hiperparâmetros")

    if modelo_nome == "Random Forest":
        n_estimators = st.slider("n_estimators:", 10, 300, 100, 10)
        max_depth = st.slider("max_depth:", 1, 20, 5)
        min_samples_split = st.slider("min_samples_split:", 2, 20, 2)

    elif modelo_nome == "Gradient Boosting":
        n_estimators = st.slider("n_estimators:", 10, 300, 100, 10)
        learning_rate = st.slider("learning_rate:", 0.01, 1.0, 0.1, 0.01)
        max_depth = st.slider("max_depth:", 1, 10, 3)

    elif modelo_nome == "Logistic Regression":
        C = st.slider("C (regularização):", 0.01, 10.0, 1.0, 0.1)
        max_iter = st.slider("max_iter:", 100, 2000, 1000, 100)

    elif modelo_nome == "SVM":
        C = st.slider("C:", 0.01, 10.0, 1.0, 0.1)
        kernel = st.selectbox("Kernel:", ["rbf", "linear", "poly"])

    st.markdown("---")

    # Split de treino/teste
    test_size = st.slider("Tamanho do conjunto de teste (%):", 10, 40, 20) / 100
    random_state = st.number_input("Random State:", 0, 999, 42)

    # Botão de treinamento
    treinar = st.button("🚀 Treinar Modelo", type="primary", use_container_width=True)

# ─────────────────────────────────────────────
# CARREGAMENTO DO DATASET
# ─────────────────────────────────────────────
@st.cache_data
def carregar_dataset(nome):
    """Carrega dataset do scikit-learn e retorna como DataFrame."""
    if nome == "Iris (flores)":
        dados = load_iris()
    elif nome == "Wine (vinhos)":
        dados = load_wine()
    else:
        dados = load_breast_cancer()

    df = pd.DataFrame(dados.data, columns=dados.feature_names)
    df["target"] = dados.target
    df["classe"] = [dados.target_names[t] for t in dados.target]

    return df, dados.feature_names, dados.target_names

df_raw, feature_names, class_names = carregar_dataset(dataset_nome)

# ─────────────────────────────────────────────
# VISÃO GERAL DO DATASET
# ─────────────────────────────────────────────
st.header("1. Dataset")

col_info1, col_info2, col_info3, col_info4 = st.columns(4)
col_info1.metric("Amostras", f"{len(df_raw):,}")
col_info2.metric("Features", len(feature_names))
col_info3.metric("Classes", len(class_names))
col_info4.metric("Balanceamento", "Verificar abaixo")

col_dados, col_distrib = st.columns([2, 1])

with col_dados:
    st.dataframe(df_raw.head(10), use_container_width=True)

with col_distrib:
    # Distribuição das classes
    dist_classes = df_raw["classe"].value_counts().reset_index()
    dist_classes.columns = ["Classe", "Contagem"]

    fig_dist = px.pie(
        dist_classes,
        values="Contagem",
        names="Classe",
        title="Distribuição das Classes",
        hole=0.4
    )
    fig_dist.update_layout(height=300)
    st.plotly_chart(fig_dist, use_container_width=True)

st.divider()

# ─────────────────────────────────────────────
# TREINAMENTO DO MODELO
# ─────────────────────────────────────────────
if treinar or "modelo_treinado" in st.session_state:

    if treinar:
        # Prepara os dados
        X = df_raw[list(feature_names)]
        y = df_raw["target"]

        # Split treino/teste com estratificação
        X_train, X_test, y_train, y_test = train_test_split(
            X, y,
            test_size=test_size,
            random_state=random_state,
            stratify=y            # Mantém proporção das classes
        )

        # Normalização (importante para LR e SVM)
        scaler = StandardScaler()
        X_train_sc = scaler.fit_transform(X_train)
        X_test_sc = scaler.transform(X_test)

        # Instancia o modelo conforme seleção
        if modelo_nome == "Random Forest":
            modelo = RandomForestClassifier(
                n_estimators=n_estimators,
                max_depth=max_depth,
                min_samples_split=min_samples_split,
                random_state=random_state
            )
        elif modelo_nome == "Gradient Boosting":
            modelo = GradientBoostingClassifier(
                n_estimators=n_estimators,
                learning_rate=learning_rate,
                max_depth=max_depth,
                random_state=random_state
            )
        elif modelo_nome == "Logistic Regression":
            modelo = LogisticRegression(C=C, max_iter=max_iter, random_state=random_state)
        else:
            modelo = SVC(C=C, kernel=kernel, probability=True, random_state=random_state)

        # Treinamento
        with st.spinner(f"Treinando {modelo_nome}..."):
            modelo.fit(X_train_sc, y_train)

            # Cross-validation (5-fold)
            cv_scores = cross_val_score(modelo, X_train_sc, y_train, cv=5, scoring="accuracy")

            # Predições
            y_pred = modelo.predict(X_test_sc)
            y_proba = modelo.predict_proba(X_test_sc)

        # Salva no session_state para não perder ao interagir
        st.session_state.modelo_treinado = {
            "modelo": modelo,
            "scaler": scaler,
            "X_test": X_test,
            "X_test_sc": X_test_sc,
            "y_test": y_test,
            "y_pred": y_pred,
            "y_proba": y_proba,
            "cv_scores": cv_scores,
            "feature_names": list(feature_names),
            "class_names": list(class_names),
            "X_train": X_train,
        }
        st.success("Modelo treinado com sucesso!")

    # Recupera do session_state
    estado = st.session_state.modelo_treinado
    modelo = estado["modelo"]
    y_test = estado["y_test"]
    y_pred = estado["y_pred"]
    y_proba = estado["y_proba"]
    cv_scores = estado["cv_scores"]
    f_names = estado["feature_names"]
    c_names = estado["class_names"]

    st.header("2. Resultados do Modelo")

    # ─────────────────────────────────────────────
    # MÉTRICAS GERAIS
    # ─────────────────────────────────────────────
    acc = accuracy_score(y_test, y_pred)
    cv_media = cv_scores.mean()
    cv_std = cv_scores.std()

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Acurácia (Teste)", f"{acc:.3f}")
    m2.metric("CV Média (5-fold)", f"{cv_media:.3f}")
    m3.metric("CV Desvio Padrão", f"±{cv_std:.3f}")
    m4.metric("Amostras de Teste", len(y_test))

    st.divider()

    col_conf, col_feat = st.columns(2)

    with col_conf:
        # Matriz de Confusão
        st.subheader("Matriz de Confusão")
        cm = confusion_matrix(y_test, y_pred)

        fig_cm = px.imshow(
            cm,
            text_auto=True,
            x=[f"Pred: {c}" for c in c_names],
            y=[f"Real: {c}" for c in c_names],
            color_continuous_scale="Blues",
            title=""
        )
        fig_cm.update_layout(height=350)
        st.plotly_chart(fig_cm, use_container_width=True)

    with col_feat:
        # Feature Importance (modelos baseados em árvore)
        if hasattr(modelo, "feature_importances_"):
            st.subheader("Importância das Features")

            importancias = pd.DataFrame({
                "Feature": f_names,
                "Importância": modelo.feature_importances_
            }).sort_values("Importância", ascending=True)

            fig_feat = px.bar(
                importancias,
                x="Importância", y="Feature",
                orientation="h",
                title="",
                color="Importância",
                color_continuous_scale="Viridis"
            )
            fig_feat.update_layout(height=350, coloraxis_showscale=False)
            st.plotly_chart(fig_feat, use_container_width=True)

        else:
            # Para LR: coeficientes
            st.subheader("Coeficientes do Modelo")
            if hasattr(modelo, "coef_"):
                coef_df = pd.DataFrame(
                    np.abs(modelo.coef_).mean(axis=0).reshape(1, -1),
                    columns=f_names
                ).T.reset_index()
                coef_df.columns = ["Feature", "Importância"]
                coef_df = coef_df.sort_values("Importância", ascending=True)

                fig_coef = px.bar(coef_df, x="Importância", y="Feature", orientation="h")
                fig_coef.update_layout(height=350)
                st.plotly_chart(fig_coef, use_container_width=True)

    # ─────────────────────────────────────────────
    # PREDIÇÃO MANUAL
    # ─────────────────────────────────────────────
    st.divider()
    st.header("3. Fazer Nova Predição")
    st.caption("Ajuste os sliders e obtenha a predição do modelo em tempo real.")

    X_ref = estado["X_train"]
    inputs = {}

    cols_pred = st.columns(min(4, len(f_names)))
    for i, feat in enumerate(f_names):
        with cols_pred[i % 4]:
            val = st.slider(
                feat,
                float(X_ref[feat].min()),
                float(X_ref[feat].max()),
                float(X_ref[feat].mean()),
                key=f"pred_{feat}"
            )
            inputs[feat] = val

    # Prepara e prediz
    X_novo = pd.DataFrame([inputs])
    X_novo_sc = estado["scaler"].transform(X_novo)
    pred_classe = modelo.predict(X_novo_sc)[0]
    pred_proba = modelo.predict_proba(X_novo_sc)[0]

    st.markdown(f"### Predição: **{c_names[pred_classe]}**")

    # Gauge de probabilidade da classe predita
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=pred_proba[pred_classe] * 100,
        title={"text": f"Confiança: {c_names[pred_classe]}"},
        gauge={"axis": {"range": [0, 100]}, "bar": {"color": "#636EFA"},
               "steps": [{"range": [0, 50], "color": "#FFCCCC"},
                          {"range": [50, 75], "color": "#FFF3CC"},
                          {"range": [75, 100], "color": "#CCFFCC"}]}
    ))
    fig_gauge.update_layout(height=300)
    st.plotly_chart(fig_gauge, use_container_width=True)

else:
    st.info("Configure os parâmetros na barra lateral e clique em **Treinar Modelo** para começar.")
