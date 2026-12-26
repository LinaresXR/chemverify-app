import numpy as np
import plotly.graph_objects as go
import streamlit as st
from src.thermo import (
    COMBUSTIBLES_ESTANDAR,
    R_L_ATM,
    delta_s_isocorico,
    expansion_adiabatica,
    gas_ideal_volumen,
    temperatura_adiabatica_llama,
)
from src.periodic_table import ELEMENTOS, buscar_elemento, estado_en_temperatura
from src.units import convertir_cantidad, convertir_temperatura_a_kelvin

st.set_page_config(page_title="ChemVerify — Ingeniería Química", page_icon="🧪", layout="wide")

st.title("🧪 ChemVerify")
st.caption("Calculadora y validador físico/dimensional para Ingeniería Química")

modulo = st.sidebar.radio(
    "Módulo",
    ["Gas Ideal (PV = nRT)", "Entropía Isocórica (ΔS)", "Expansión Adiabática", "Temperatura Adiabática de Llama", "Conversor de Unidades", "Tabla Periódica"],
)

if modulo == "Gas Ideal (PV = nRT)":
    st.subheader("Cálculo de Volumen — Gas Ideal (con validación Pint)")
    col1, col2, col3, col4 = st.columns(4)
    n = col1.number_input("Moles (n) [mol]", min_value=0.01, value=2.0, step=0.1)
    t_val = col2.number_input("Temperatura", value=25.0, step=1.0)
    t_unit = col3.selectbox("Unidad T", ["°C", "K", "°F"])
    p_val = col4.number_input("Presión", min_value=0.01, value=1.5, step=0.1)

    p_col, v_col = st.columns(2)
    p_unit = p_col.selectbox("Unidad P", ["atm", "bar", "kPa"])
    v_unit = v_col.selectbox("Unidad V salida", ["L", "mL", "m^3"])

    try:
        t_k = convertir_temperatura_a_kelvin(t_val, t_unit)
        p_atm = convertir_cantidad(p_val, p_unit, "atm")
        _, v_l = gas_ideal_volumen(n, t_k - 273.15, p_atm)
        v_out = convertir_cantidad(v_l, "liter", v_unit)

        c1, c2, c3 = st.columns(3)
        c1.metric("Temperatura absoluta (T)", f"{t_k:.2f} K")
        c2.metric("Presión normalizada", f"{p_atm:.4f} atm")
        c3.metric(f"Volumen ({v_unit})", f"{v_out:.4f} {v_unit}")
        st.success("✅ Coherencia dimensional validada con Pint antes de evaluar PV = nRT.")

        reporte = (
            f"# Reporte ChemVerify — Gas Ideal\n"
            f"- n: {n:.2f} mol\n"
            f"- T: {t_val:.2f} {t_unit} ({t_k:.2f} K)\n"
            f"- P: {p_val:.2f} {p_unit} ({p_atm:.4f} atm)\n"
            f"- V: {v_out:.4f} {v_unit}\n"
        )
        st.download_button("Descargar reporte (.md)", reporte, file_name="chemverify_gas_ideal.md")
    except ValueError as e:
        st.error(f"⚠️ Error físico/dimensional: {e}")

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
        reporte_s = (
            f"# Reporte ChemVerify — Entropía Isocórica\n"
            f"- n: {n:.2f} mol\n"
            f"- T1: {t1:.2f} K | T2: {t2:.2f} K\n"
            f"- ΔS (Cv = 1.5 R): {ds:.2f} J/K\n"
        )
        st.download_button("Descargar reporte (.md)", reporte_s, file_name="chemverify_entropia_isocorica.md")
    except ValueError as e:
        st.error(f"⚠️ Error físico: {e}")

elif modulo == "Expansión Adiabática":
    st.subheader("Expansión / Compresión Adiabática Reversible (Q = 0)")
    col1, col2, col3, col4 = st.columns(4)
    n = col1.number_input("Moles [mol]", min_value=0.01, value=2.0, step=0.5)
    t1 = col2.number_input("T1 [K]", min_value=0.1, value=400.0, step=10.0)
    v1 = col3.number_input("V1 [L]", min_value=0.1, value=10.0, step=1.0)
    v2 = col4.number_input("V2 [L]", min_value=0.1, value=30.0, step=1.0)

    gamma = st.selectbox("Relación Cp/Cv (γ)", [("Monoatómico (5/3)", 5.0 / 3.0), ("Diatómico (7/5)", 1.4)], format_func=lambda x: x[0])[1]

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
        st.plotly_chart(fig, width="stretch")
        reporte_adia = (
            f"# Reporte ChemVerify — Expansión Adiabática\n"
            f"- n: {n:.2f} mol | γ: {gamma:.4f}\n"
            f"- T1: {t1:.2f} K -> T2: {t2:.2f} K\n"
            f"- V1: {v1:.2f} L -> V2: {v2:.2f} L\n"
            f"- ΔU: {du:.2f} J | W: {w:.2f} J\n"
        )
        st.download_button("Descargar reporte (.md)", reporte_adia, file_name="chemverify_expansion_adiabatica.md")
    except ValueError as e:
        st.error(f"⚠️ Error físico: {e}")

elif modulo == "Temperatura Adiabática de Llama":
    st.subheader("Estimación Simplificada de Temperatura Adiabática de Llama (Q = 0)")
    col1, col2, col3 = st.columns(3)
    combustible = col1.selectbox("Combustible", list(COMBUSTIBLES_ESTANDAR.keys()))
    t_ini = col2.number_input("T inicial [K]", min_value=1.0, value=298.15, step=10.0)
    exceso_aire = col3.number_input("Exceso de aire [%]", min_value=0.0, value=0.0, step=10.0)

    try:
        t_ad = temperatura_adiabatica_llama(combustible, t_inicial_k=t_ini, exceso_aire_pct=exceso_aire)
        st.metric("Temperatura adiabática estimada (T_ad)", f"{t_ad:.1f} K")
        if exceso_aire > 0:
            st.info("ℹ️ El exceso de aire diluye los gases de combustión y reduce T_ad respecto a la condición estequiométrica.")
        else:
            st.success("✅ Condición estequiométrica base (sin dilución adicional por exceso de aire).")
        reporte_llama = (
            f"# Reporte ChemVerify — Temperatura Adiabática de Llama\n"
            f"- Combustible: {combustible}\n"
            f"- T inicial: {t_ini:.2f} K | Exceso de aire: {exceso_aire:.1f}%\n"
            f"- T_ad estimada: {t_ad:.1f} K\n"
        )
        st.download_button("Descargar reporte (.md)", reporte_llama, file_name="chemverify_llama.md")
    except ValueError as e:
        st.error(f"⚠️ Error físico: {e}")


elif modulo == "Conversor de Unidades":
    st.subheader("Conversor Dimensional para Ingeniería Química (Pint)")
    categoria = st.selectbox(
        "Categoría",
        [
            "Temperatura",
            "Presión",
            "Energía / Entalpía",
            "Flujo volumétrico",
            "Viscosidad dinámica",
            "Masa",
            "Volumen",
            "Longitud",
        ],
    )

    if categoria == "Temperatura":
        c1, c2, c3 = st.columns(3)
        val = c1.number_input("Valor", value=25.0, step=1.0)
        u_orig = c2.selectbox("De", ["°C", "K", "°F"])
        u_dest = c3.selectbox("A", ["K", "°C", "°F"])
        try:
            t_k = convertir_temperatura_a_kelvin(val, u_orig)
            if u_dest == "K":
                out = t_k
            elif u_dest == "°C":
                out = t_k - 273.15
            else:
                out = (t_k - 273.15) * 9.0 / 5.0 + 32.0
            st.metric(f"Resultado ({u_dest})", f"{out:.4f} {u_dest}")
            rep_u = f"# Reporte ChemVerify — Conversión de Temperatura\n- {val:.4f} {u_orig} = {out:.4f} {u_dest}\n"
            st.download_button("Descargar reporte (.md)", rep_u, file_name="chemverify_temp.md")
        except ValueError as e:
            st.error(f"⚠️ {e}")
    else:
        unidades_cat = {
            "Presión": ["atm", "bar", "Pa", "kPa", "MPa", "psi", "mmHg"],
            "Energía / Entalpía": ["J", "kJ", "cal", "kcal", "BTU", "kWh"],
            "Flujo volumétrico": ["L/min", "m^3/h", "gal/min", "L/s"],
            "Viscosidad dinámica": ["Pa*s", "cP", "P"],
            "Masa": ["kg", "g", "lb", "t"],
            "Volumen": ["L", "mL", "m^3", "gal"],
            "Longitud": ["m", "cm", "mm", "km", "in", "ft"],
        }
        lista_u = unidades_cat[categoria]
        c1, c2, c3 = st.columns(3)
        val = c1.number_input("Valor", value=1.0, step=0.5)
        u_orig = c2.selectbox("De", lista_u, index=0)
        u_dest = c3.selectbox("A", lista_u, index=min(1, len(lista_u) - 1))
        try:
            out = convertir_cantidad(val, u_orig, u_dest)
            st.metric(f"Resultado ({u_dest})", f"{out:.6g} {u_dest}")
            st.success("✅ Conversión dimensional validada con Pint.")
            rep_u = (
                f"# Reporte ChemVerify — Conversión ({categoria})\n"
                f"- {val:.6g} {u_orig} = {out:.6g} {u_dest}\n"
            )
            st.download_button("Descargar reporte (.md)", rep_u, file_name="chemverify_conversion.md")
        except ValueError as e:
            st.error(f"⚠️ Error dimensional: {e}")

elif modulo == "Tabla Periódica":
    st.subheader("Tabla Periódica Interactiva (estilo Ptable)")

    col_ctrl1, col_ctrl2, col_ctrl3 = st.columns([2, 1.4, 1.4])
    consulta = col_ctrl1.text_input("Buscar por símbolo, nombre o Z", placeholder="Ej. Fe, Oxígeno, 26")
    grupos = ["Todos"] + sorted({e["grupo"] for e in ELEMENTOS})
    grupo_sel = col_ctrl2.selectbox("Familia / Grupo", grupos)
    temp_c = col_ctrl3.slider("Temperatura ( °C )", min_value=-260, max_value=3500, value=25, step=5)
    temp_k = temp_c + 273.15

    opciones_elem = [f"{e['z']} — {e['simbolo']} ({e['nombre']})" for e in ELEMENTOS]
    encontrado = buscar_elemento(consulta) if consulta.strip() else None
    default_idx = 0
    if encontrado:
        default_idx = next((i for i, e in enumerate(ELEMENTOS) if e["z"] == encontrado["z"]), 0)

    sel_label = st.selectbox("Elemento seleccionado", opciones_elem, index=default_idx)
    elem_activo = ELEMENTOS[opciones_elem.index(sel_label)]
    estado_actual = estado_en_temperatura(elem_activo, temp_k)

    colores_grupo = {
        "No metal": "#1f6f43",
        "Gas noble": "#4a3b7a",
        "Metal alcalino": "#8a4b14",
        "Alcalinotérreo": "#7a6414",
        "Metal postransición": "#2c5e7a",
        "Metaloide": "#2b6e6c",
        "Halógeno": "#2d4f8a",
        "Metal de transición": "#7d2d3b",
    }

    # Mapa 18x7
    grid_map = {
        (e["periodo"], e["grupo_col"]): e
        for e in ELEMENTOS
        if 1 <= e.get("periodo", 0) <= 7 and 1 <= e.get("grupo_col", 0) <= 18
    }

    celdas_html = []
    for fila in range(1, 8):
        for col in range(1, 19):
            e = grid_map.get((fila, col))
            if not e:
                celdas_html.append('<div class="pt-empty"></div>')
                continue
            est = estado_en_temperatura(e, temp_k)
            bg = colores_grupo.get(e["grupo"], "#333a45")
            dim = "opacity: 0.25;" if (grupo_sel != "Todos" and e["grupo"] != grupo_sel) else ""
            active = "outline: 2px solid #ffffff; transform: scale(1.04); z-index: 2;" if e["z"] == elem_activo["z"] else ""
            badge = {"Sólido": "S", "Líquido": "L", "Gas": "G"}.get(est, "?")
            celdas_html.append(
                f'<div class="pt-cell" style="background:{bg};{dim}{active}" title="{e["nombre"]} ({est})">'
                f'<div class="pt-top"><span>{e["z"]}</span><span>{badge}</span></div>'
                f'<div class="pt-sym">{e["simbolo"]}</div>'
                f'<div class="pt-mass">{e["masa_mol"]:.2f}</div>'
                f'</div>'
            )

    grid_html = f"""
    <style>
      .pt-grid {{
        display: grid;
        grid-template-columns: repeat(18, minmax(0, 1fr));
        gap: 4px;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      }}
      .pt-empty {{ min-height: 58px; }}
      .pt-cell {{
        min-height: 58px;
        border-radius: 6px;
        padding: 4px 5px;
        color: #f4f6f8;
        border: 1px solid rgba(255,255,255,0.14);
        display: flex;
        flex-direction: column;
        justify-content: space-between;
      }}
      .pt-top {{ display: flex; justify-content: space-between; font-size: 10px; opacity: 0.9; }}
      .pt-sym {{ font-size: 15px; font-weight: 700; line-height: 1.05; text-align: center; }}
      .pt-mass {{ font-size: 9px; text-align: center; opacity: 0.88; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
      .pt-legend {{ display: flex; gap: 14px; flex-wrap: wrap; margin-top: 10px; font-size: 12px; color: #cbd5e1; }}
    </style>
    <div class="pt-grid">{"".join(celdas_html)}</div>
    <div class="pt-legend">
      <span><b>S</b> = Sólido</span>
      <span><b>L</b> = Líquido</span>
      <span><b>G</b> = Gas</span>
      <span>Nota: catálogo base ampliable a los 118 elementos.</span>
    </div>
    """

    col_ficha, col_tabla = st.columns([1.15, 2.85])
    with col_ficha:
        bg_act = colores_grupo.get(elem_activo["grupo"], "#1f6f43")
        st.markdown(
            f'<div style="background:{bg_act};padding:14px;border-radius:10px;color:#fff;margin-bottom:10px;">'
            f'<div style="font-size:13px;opacity:0.9;">Z = {elem_activo["z"]} · {estado_actual} a {temp_c} °C</div>'
            f'<div style="font-size:38px;font-weight:800;line-height:1.1;">{elem_activo["simbolo"]}</div>'
            f'<div style="font-size:18px;font-weight:600;">{elem_activo["nombre"]}</div>'
            f'<div style="font-size:13px;opacity:0.92;">{elem_activo["masa_mol"]} g/mol</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
        en_txt = f"{elem_activo['en']}" if elem_activo["en"] is not None else "N/D"
        st.write(f"**Familia:** {elem_activo['grupo']}")
        st.write(f"**Densidad (ref.):** {elem_activo['rho_kg_m3']} kg/m³")
        st.write(f"**Electronegatividad:** {en_txt}")
        st.write(f"**T. fusión:** {elem_activo['t_fus_k']} K")
        st.write(f"**T. ebullición:** {elem_activo['t_eb_k']} K")

        rep_elem = (
            f"# Ficha ChemVerify — {elem_activo['nombre']} ({elem_activo['simbolo']})\n"
            f"- Z: {elem_activo['z']} | Masa molar: {elem_activo['masa_mol']} g/mol\n"
            f"- Familia: {elem_activo['grupo']}\n"
            f"- Estado a {temp_c} °C ({temp_k:.2f} K): {estado_actual}\n"
            f"- Densidad (ref.): {elem_activo['rho_kg_m3']} kg/m³\n"
            f"- Electronegatividad: {en_txt}\n"
            f"- T_fusión: {elem_activo['t_fus_k']} K | T_ebullición: {elem_activo['t_eb_k']} K\n"
        )
        st.download_button(
            "Descargar ficha (.md)",
            rep_elem,
            file_name=f"elemento_{elem_activo['simbolo'].lower()}.md",
        )

    with col_tabla:
        st.components.v1.html(grid_html, height=495, scrolling=True)
