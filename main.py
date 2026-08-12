import streamlit as st
import pandas as pd
import plotly.express as px

# =========================
# 🎨 TEMA ESCURO (BLOOMBERG STYLE)
# =========================

st.markdown("""
<style>
body {
    background-color: #0e1117;
    color: white;
}
.metric-container {
    background-color: #111827;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("📡 Estratégia Antifrágil 2026 — Terminal")

# =========================
# 📡 STATUS (TEMPO REAL)
# =========================

colA, colB, colC = st.columns(3)

colA.success("🟢 Sistema ativo")
colB.info("⏱️ Atualização: 12:00 BRT")
colC.warning("📊 Modo: Estratégico")

st.markdown("---")

# =========================
# 🧱 PILARES (NOMES DO DECK)
# =========================

portfolio_names = {
    "Resiliência (25%)": ["PETR4", "BBAS3", "CMIG4"],
    "Renda Isenta (25%)": ["HGLG11", "CPTS11", "KNCA11"],
    "Blindagem Global (20%)": ["IVVB11"],
    "Eficiência Privada (20%)": ["WEGE3", "ITUB4"],
    "Caixa de Oportunidade (10%)": ["Tesouro Selic"]
}

# =========================
# 🎯 KPI TOPO
# =========================

k1, k2, k3, k4 = st.columns(4)

k1.metric("🌎 Global", "20%", "+15% vs básico")
k2.metric("💸 Renda", "Alta", "FIIs + dividendos")
k3.metric("🛡️ Defesa", "Estrutural", "Antifrágil")
k4.metric("⚡ Caixa", "10%", "Liquidez")

st.markdown("---")

# =========================
# 📊 GRID PRINCIPAL
# =========================

left, right = st.columns([2,1])

# =========================
# 📊 GRÁFICO ALOCAÇÃO
# =========================

with left:
    st.markdown("### 📊 Alocação por Pilar")

    df = pd.DataFrame({
        "Pilar": list(portfolio_names.keys()),
        "Peso": [25,25,20,20,10]
    })

    fig = px.pie(df, values="Peso", names="Pilar", hole=0.65)
    st.plotly_chart(fig, use_container_width=True)

    # =========================
    # 📈 SIMULAÇÃO
    # =========================

    st.markdown("### 📈 Projeção de Crescimento")

    months = list(range(120))
    rate = 0.0095

    invest = [1000 + 600*m for m in months]
    wealth = [1000*(1+rate)**m + 600*((1+rate)**m - 1)/rate for m in months]

    df2 = pd.DataFrame({
        "Meses": months,
        "Investido": invest,
        "Patrimônio": wealth
    })

    fig2 = px.line(df2, x="Meses", y=["Investido", "Patrimônio"])
    st.plotly_chart(fig2, use_container_width=True)

# =========================
# 📊 LATERAL
# =========================

with right:
    st.markdown("### 🧠 Score Inteligente")

    score = {
        "Proteção": 9,
        "Retorno": 8,
        "Diversificação": 9,
        "Liquidez": 8
    }

    df_score = pd.DataFrame({
        "Critério": list(score.keys()),
        "Valor": list(score.values())
    })

    fig_radar = px.line_polar(df_score, r="Valor", theta="Critério", line_close=True)
    st.plotly_chart(fig_radar, use_container_width=True)

    st.markdown("### 📡 Status dos Ativos")

    for pillar, ativos in portfolio_names.items():
        st.markdown(f"**{pillar}**")
        for a in ativos:
            st.write(f"🟢 {a}")

# =========================
# 📋 TABELA ESTILO TERMINAL
# =========================

st.markdown("---")
st.markdown("## 📋 Estrutura Completa da Carteira")

rows = []
for p, ativos in portfolio_names.items():
    for a in ativos:
        rows.append([p, a])

df_table = pd.DataFrame(rows, columns=["Pilar", "Ativo"])

st.dataframe(df_table, use_container_width=True)

# =========================
# ⚖️ COMPARAÇÃO
# =========================

st.markdown("## ⚖️ Comparação Estratégica")

df_compare = pd.DataFrame({
    "Critério": ["Global", "Proteção", "Renda", "Caixa", "Flexibilidade"],
    "Iniciante": [5,6,6,3,5],
    "Antifrágil": [9,9,8,9,9]
})

fig_cmp = px.bar(df_compare, x="Critério", y=["Iniciante","Antifrágil"], barmode="group")
st.plotly_chart(fig_cmp, use_container_width=True)

# =========================
# 📐 FÓRMULA
# =========================

st.markdown("## 📐 Modelo Matemático")
st.latex(r"M = P(1+i)^t + A \frac{(1+i)^t - 1}{i}")

# =========================
# 🚨 ALERTAS INTELIGENTES
# =========================

st.markdown("## 🚨 Alertas")

st.success("Sistema operando normalmente")
st.info("Carteira balanceada dentro do esperado")

# =========================
# 📊 PERFORMANCE 2025
# =========================

st.markdown("## 📊 Benchmark 2025")

c1,c2,c3,c4 = st.columns(4)
c1.metric("PETR4", "+42.5%")
c2.metric("CMIG4", "+18.2%")
c3.metric("IVVB11", "+24.1%")
c4.metric("IBOV", "+10.5%")

# =========================
# FOOTER
# =========================

st.markdown("---")
st.caption("Terminal Antifrágil v1.0 | Desenvolvido por Arthur Cordeiro Rezende | Estratégia institucional")
