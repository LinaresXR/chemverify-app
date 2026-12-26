import numpy as np
import plotly.graph_objects as go
import streamlit as st
from src.thermo import R_L_ATM, gas_ideal_volumen, delta_s_isocorico, expansion_adiabatica

st.set_page_config(page_title="ChemVerify — Ingeniería Química", page_icon="🧪", layout="wide")

st.title("🧪 ChemVerify")
st.caption("Calculadora y validador físico/dimensional para Ingeniería Química (CUCEI)")

modulo = st.sidebar.radio(
    "Módulo",
    ["Gas Ideal (PV = nRT)", "Entropía Isocórica (ΔS)", "Expansión Adiabática"],
)

if modulo == "Gas Ideal (PV = nRT)":
    st.subheader("Cálculo de Volumen — Gas Ideal")
    col1, col2, col3 = st.columns(3)
    n = col1.number_input("Moles (n) [mol]", min_value=0.01, value=2.0, step=0.1)
    t_c = col2.number_input("Temperatura [°C]", value=25.0, step=1.0)
    p_atm = col3.number_input("Presión [atm]", min_value=0.01, value=1.5, step=0.1)

    try:
        t_k, v_l = gas_ideal_volumen(n, t_c, p_atm)
        c1, c2 = st.columns(2)
        c1.metric("Temperatura absoluta (T)", f"{t_k:.2f} K")
        c2.metric("Volumen (V)", f"{v_l:.2f} L")
        st.success("✅ Coherencia física: Temperatura convertida a Kelvin antes de aplicar R = 0.08206 L·atm/(mol·K).")
    except ValueError as e:
        st.error(f"⚠️ Error físico: {e}")

elif modulo == "Entropía Isocórica (ΔS)":
    st.subheader("Variación de Entropía a Volumen Constante")
    col1, col2, col3 = st.columns(3)
    n = col1.number_input("Moles (n) [mol]", min_value=0.01, value=3.0, step=0.5)
    t1 = col2.number_input("T inicial [K]", min_value=0.1, value=500.0, step=10.0)
    t2 = col3.number_input("T final [K]", min_value=0.1, value=300.0, step=10.0)

    try:
        ds = delta_s_isocorico(n, t1, t2)
        st.metric("ΔS (gas monoatómico, Cv = 1.5 R)", f"{ds:.2f} J/K")
        if t2 < t1 and ds < 0:
            st.success("✅ Signo correcto: al enfriar a volumen constante, la entropía disminuye (ΔS < 0).")
        elif t2 > t1 and ds > 0:
            st.success("✅ Signo correcto: al calentar a volumen constante, la entropía aumenta (ΔS > 0).")
        else:
            st.info("ℹ️ Proceso isotérmico: ΔS = 0 J/K.")
    except ValueError as e:
        st.error(f"⚠️ Error físico: {e}")

elif modulo == "Expansión Adiabática":
    st.subheader("Expansión / Compresión Adiabática Reversible (Q = 0)")
    col1, col2, col3, col4 = st.columns(4)
    n = col1.number_input("Moles [mol]", min_value=0.01, value=2.0, step=0.5)
    t1 = col2.number_input("T1 [K]", min_value=0.1, value=400.0, step=10.0)
    v1 = col3.number_input("V1 [L]", min_value=0.1, value=10.0, step=1.0)
    v2 = col4.number_input("V2 [L]", min_value=0.1, value=30.0, step=1.0)

    gamma = 5.0 / 3.0

    try:
        t2, du, w = expansion_adiabatica(n, t1, v1, v2, gamma=gamma)
        c1, c2, c3 = st.columns(3)
        c1.metric("T2", f"{t2:.2f} K")
        c2.metric("ΔU", f"{du:.2f} J")
        c3.metric("Trabajo (W)", f"{w:.2f} J")
        if v2 > v1:
            st.success("✅ Expansión: el gas se enfría (T2 < T1) y hace trabajo sobre el entorno (W < 0).")
        else:
            st.success("✅ Compresión: el gas se calienta (T2 > T1) y recibe trabajo (W > 0).")

        v_grid = np.linspace(min(v1, v2), max(v1, v2), 100)
        p1_atm = (n * R_L_ATM * t1) / v1
        p_adia = p1_atm * ((v1 / v_grid) ** gamma)
        p_iso = (n * R_L_ATM * t1) / v_grid

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=v_grid, y=p_adia, mode="lines", name="Adiabática (P·V^γ = cte)"))
        fig.add_trace(
            go.Scatter(
                x=v_grid,
                y=p_iso,
                mode="lines",
                name=f"Isoterma T1 ({t1:.0f} K)",
                line=dict(dash="dash"),
            )
        )
        fig.update_layout(
            xaxis_title="Volumen V [L]",
            yaxis_title="Presión P [atm]",
            title="Diagrama P–V: Adiabática vs. Isoterma de referencia",
            height=380,
        )
        st.plotly_chart(fig, use_container_width=True)
    except ValueError as e:
        st.error(f"⚠️ Error físico: {e}")
