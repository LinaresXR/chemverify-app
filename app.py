ICONOS_MODULO = {
    "Gas Ideal (PV = nRT)": "🫧",
    "Entropía Isocórica (ΔS)": "📉",
    "Expansión Adiabática": "💨",
    "Temperatura Adiabática de Llama": "🔥",
    "Conversor de Unidades": "⚖️",
    "Tabla Periódica": "⚛️",
}

import difflib
import unicodedata

ALIASES_ES = {
    "hidrogeno": 1, "helio": 2, "litio": 3, "berilio": 4, "boro": 5,
    "carbono": 6, "nitrogeno": 7, "oxigeno": 8, "fluor": 9, "neon": 10,
    "sodio": 11, "magnesio": 12, "aluminio": 13, "silicio": 14, "fosforo": 15,
    "azufre": 16, "cloro": 17, "argon": 18, "potasio": 19, "calcio": 20,
    "escandio": 21, "titanio": 22, "vanadio": 23, "cromo": 24, "manganeso": 25,
    "hierro": 26, "cobalto": 27, "niquel": 28, "cobre": 29, "cinc": 30, "zinc": 30,
    "galio": 31, "germanio": 32, "arsenico": 33, "selenio": 34, "bromo": 35,
    "kripton": 36, "cripton": 36, "rubidio": 37, "estroncio": 38, "itrio": 39,
    "circonio": 40, "zirconio": 40, "niobio": 41, "molibdeno": 42, "tecnecio": 43,
    "rutenio": 44, "rodio": 45, "paladio": 46, "plata": 47, "cadmio": 48,
    "indio": 49, "estano": 50, "antimonio": 51, "telurio": 52, "yodo": 53,
    "xenon": 54, "cesio": 55, "bario": 56, "lantano": 57, "cerio": 58,
    "praseodimio": 59, "neodimio": 60, "prometio": 61, "samario": 62, "europio": 63,
    "gadolinio": 64, "terbio": 65, "disprosio": 66, "holmio": 67, "erbio": 68,
    "tulio": 69, "iterbio": 70, "lutecio": 71, "hafnio": 72, "tantalo": 73,
    "wolframio": 74, "tungsteno": 74, "renio": 75, "osmio": 76, "iridio": 77,
    "platino": 78, "oro": 79, "mercurio": 80, "talio": 81, "plomo": 82,
    "bismuto": 83, "polonio": 84, "astato": 85, "radon": 86, "francio": 87,
    "radio": 88, "actinio": 89, "torio": 90, "protactinio": 91, "uranio": 92,
    "neptunio": 93, "plutonio": 94, "americio": 95, "curio": 96, "berkelio": 97,
    "californio": 98, "einstenio": 99, "fermio": 100, "mendelevio": 101,
    "nobelio": 102, "laurencio": 103, "rutherfordio": 104, "dubnio": 105,
    "seaborgio": 106, "bohrio": 107, "hasio": 108, "meitnerio": 109,
    "darmstatio": 110, "roentgenio": 111, "copernicio": 112, "nihonio": 113,
    "flerovio": 114, "moscovio": 115, "livermorio": 116, "teneso": 117, "oganeson": 118,
}

def _norm_txt(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.strip().lower())
    return "".join(ch for ch in s if not unicodedata.combining(ch))

def buscar_candidatos(texto: str, limite: int = 6):
    q = _norm_txt(texto)
    if not q:
        return []
    if q.isdigit():
        z_num = int(q)
        exact = [e for e in ELEMENTOS if e["z"] == z_num]
        if exact:
            return exact[:limite]

    scored = []
    for e in ELEMENTOS:
        sym = _norm_txt(e["simbolo"])
        nom = _norm_txt(e["nombre"])
        alias_es = next((k for k, v in ALIASES_ES.items() if v == e["z"]), "")
        score = 0.0
        if q == sym:
            score = 1.25
        elif q == nom or q == alias_es:
            score = 1.15
        elif sym.startswith(q):
            score = 1.05
        elif nom.startswith(q) or (alias_es and alias_es.startswith(q)):
            score = 0.98
        elif q in nom or (alias_es and q in alias_es):
            score = 0.88
        else:
            r_nom = difflib.SequenceMatcher(None, q, nom).ratio()
            r_es = difflib.SequenceMatcher(None, q, alias_es).ratio() if alias_es else 0.0
            score = max(r_nom, r_es)
        if score >= 0.56:
            scored.append((score, e))

    scored.sort(key=lambda item: (-item[0], item[1]["z"]))
    return [e for _, e in scored[:limite]]

import streamlit.components.v1 as components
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

st.markdown(
     """
     <style>
    section[data-testid="stSidebar"],
    [data-testid="stSidebar"] {
        min-width: 245px !important;
        max-width: 270px !important;
        width: 255px !important;
    }
    [data-testid="stSidebar"] [data-testid="stSidebarContent"] {
        padding: 0.9rem 0.75rem !important;
    }
    [data-testid="stSidebar"] [role="radiogroup"] {
        gap: 0.3rem !important;
    }
    [data-testid="stSidebar"] [role="radiogroup"] > label {
        display: flex !important;
        align-items: flex-start !important;
        gap: 0.45rem !important;
        padding: 0.38rem 0.55rem !important;
        border-radius: 7px !important;
        font-size: 0.85rem !important;
        line-height: 1.25 !important;
    }
    </style>
     """,
     unsafe_allow_html=True,
 )
modulos_app = list(ICONOS_MODULO.keys())
modulo_prev = st.session_state.get("modulo_activo", modulos_app[0])
idx_mod = modulos_app.index(modulo_prev) if modulo_prev in modulos_app else 0
ETIQUETAS_SIDEBAR = {
    "Gas Ideal (PV = nRT)": "Gas Ideal",
    "Entropía Isocórica (ΔS)": "Entropía (ΔS)",
    "Expansión Adiabática": "Exp. Adiabática",
    "Temperatura Adiabática de Llama": "Temp. de Llama",
    "Conversor de Unidades": "Unidades",
    "Tabla Periódica": "Tabla Periódica",
}
modulo = st.sidebar.radio(
    "Secciones",
    modulos_app,
    index=int(idx_mod),
    key="sidebar_modulo_radio",
    format_func=lambda m: f"{ICONOS_MODULO.get(m, '•')} {ETIQUETAS_SIDEBAR.get(m, m)}",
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
    if "z_activo" not in st.session_state:
        st.session_state["z_activo"] = 1

    colores_grupo = {
        "No metal": "#1b5e20",
        "Gas noble": "#4a148c",
        "Metal alcalino": "#7f3b00",
        "Alcalinotérreo": "#6d5f00",
        "Metal postransición": "#0d47a1",
        "Metaloide": "#006064",
        "Halógeno": "#1a3a6b",
        "Metal de transición": "#6b1d2f",
        "Lantánido": "#4b5320",
        "Actínido": "#6e1f3f",
    }

    # Barra superior con etiquetas visibles y compactas
    b1, b2, b3, b4 = st.columns([2.1, 1.5, 1.05, 0.95])
    consulta = b1.text_input("Buscar elemento", placeholder="Símbolo, nombre o Z (ej. Fe, C, 26)")
    grupos = ["Todos"] + sorted({e["grupo"] for e in ELEMENTOS})
    grupo_sel = b2.selectbox("Familia / Grupo", grupos)
    temp_c = b3.number_input("Temperatura (°C)", min_value=-273.15, max_value=6000.0, value=25.0, step=5.0)
    temp_k = temp_c + 273.15
    b4.markdown(
        '<div style="font-size:13px;margin-bottom:6px;color:#e6edf3;">Equivalencia</div>'
        f'<div style="padding:7px 10px;border-radius:6px;background:#1e2329;border:1px solid #30363d;'
        f'text-align:center;font-size:13px;color:#e6edf3;"><b>{temp_c:g} °C</b> · {temp_k:.1f} K</div>',
        unsafe_allow_html=True,
    )

    candidatos = buscar_candidatos(consulta, limite=10) if consulta.strip() else []
    if consulta.strip():
        if candidatos:
            opciones = [
                f"{c['simbolo']} — {c['nombre']} (Z={c['z']})" for c in candidatos
            ]
            if st.session_state.get("consulta_previa") != consulta:
                st.session_state["z_activo"] = candidatos[0]["z"]
                st.session_state["consulta_previa"] = consulta

            idx_actual = next(
                (i for i, c in enumerate(candidatos) if c["z"] == st.session_state["z_activo"]),
                0,
            )
            with b1:
                elegido = st.selectbox(
                    "Coincidencias",
                    opciones,
                    index=idx_actual,
                    key="pt_search_dropdown",
                    label_visibility="collapsed",
                )
            z_elegido = candidatos[opciones.index(elegido)]["z"]
            if z_elegido != st.session_state["z_activo"]:
                st.session_state["z_activo"] = z_elegido
                st.rerun()
        else:
            with b1:
                st.caption("Sin coincidencias cercanas.")
    else:
        st.session_state["consulta_previa"] = ""

    elem_activo = next(
        (e for e in ELEMENTOS if e["z"] == st.session_state["z_activo"]),
        ELEMENTOS[0],
    )
    estado_actual = estado_en_temperatura(elem_activo, temp_k)

    # CSS estilo Ptable: casillas compactas y selector exacto (evita marcar 50-56 al elegir 5)
    css_lines = [
        "<style>",
        '.block-container { padding-top: 3.6rem !important; max-width: 98% !important; }',
        '[data-testid="stHorizontalBlock"] { gap: 3px !important; }',
        '[data-testid="stColumn"] { min-width: 0 !important; }',
        '[data-testid="stButton"] > button { '
        '  height: 46px !important; min-height: 46px !important; '
        '  padding: 2px 1px !important; border-radius: 3px !important; '
        '  border: 1px solid rgba(255,255,255,0.22) !important; '
        '  box-shadow: none !important; }',
        '[data-testid="stButton"] > button p { '
        '  font-size: 0.72rem !important; font-weight: 700 !important; '
        '  line-height: 1.08 !important; margin: 0 !important; '
        '  white-space: pre-line !important; text-align: center !important; '
        '  color: #ffffff !important; }',
    ]
    for e in ELEMENTOS:
        bg = colores_grupo.get(e["grupo"], "#2d333b")
        dim = "opacity: 0.22 !important;" if (grupo_sel != "Todos" and e["grupo"] != grupo_sel) else ""
        active = (
            "outline: 2px solid #ffffff !important; outline-offset: -1px !important;"
            if e["z"] == elem_activo["z"]
            else ""
        )
        css_lines.append(
            f'.st-key-pt_tile_{e["z"]} [data-testid="stButton"] > button {{ background-color: {bg} !important; {dim} {active} }}'
        )
    css_lines.append("</style>")
    st.markdown("\n".join(css_lines), unsafe_allow_html=True)
    st.markdown('<style>[data-testid="stHeaderActionElements"] { display: none !important; }.stMarkdown h1 a, .stMarkdown h2 a, .stMarkdown h3 a { display: none !important; }</style>', unsafe_allow_html=True)

    # Layout principal Ptable: Panel izquierdo (tarjeta + tabla de propiedades) | Derecha (cuadrícula 18x9)
    col_panel, col_grid = st.columns([1.05, 3.95], gap="small")

    with col_panel:
        bg_act = colores_grupo.get(elem_activo["grupo"], "#1b5e20")
        st.markdown(
            f'<div style="background:{bg_act};border:1px solid rgba(255,255,255,0.25);border-radius:4px;'
            f'padding:14px 14px 16px;color:#fff;margin-bottom:8px;">'
            f'<div style="display:flex;justify-content:space-between;font-size:15px;opacity:0.95;">'
            f'<span>{elem_activo["z"]}</span><span>{elem_activo["simbolo"]}</span></div>'
            f'<div style="font-size:48px;font-weight:800;line-height:1.05;margin:4px 0;">{elem_activo["simbolo"]}</div>'
            f'<div style="font-size:20px;font-weight:600;line-height:1.15;">{elem_activo["nombre"]}</div>'
            f'<div style="font-size:14px;opacity:0.92;margin-top:2px;">{elem_activo["masa_mol"]}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        en_txt = f"{elem_activo['en']}" if elem_activo.get("en") is not None else "N/D"
        rho_txt = f"{elem_activo['rho_kg_m3']} kg/m³" if elem_activo.get("rho_kg_m3") is not None else "N/D"
        tfus_txt = f"{elem_activo['t_fus_k']} K" if elem_activo.get("t_fus_k") is not None else "N/D"
        teb_txt = f"{elem_activo['t_eb_k']} K" if elem_activo.get("t_eb_k") is not None else "N/D"

        props_html = (
            '<div style="background:#161b22;border:1px solid #30363d;border-radius:4px;font-size:13px;color:#e6edf3;">'
            f'<div style="display:flex;justify-content:space-between;padding:7px 10px;border-bottom:1px solid #21262d;"><span style="color:#8b949e;">Serie</span><span>{elem_activo["grupo"]}</span></div>'
            f'<div style="display:flex;justify-content:space-between;padding:7px 10px;border-bottom:1px solid #21262d;"><span style="color:#8b949e;">Estado ({temp_c:g} °C)</span><span>{estado_actual}</span></div>'
            f'<div style="display:flex;justify-content:space-between;padding:7px 10px;border-bottom:1px solid #21262d;"><span style="color:#8b949e;">Peso atómico</span><span>{elem_activo["masa_mol"]} g/mol</span></div>'
            f'<div style="display:flex;justify-content:space-between;padding:7px 10px;border-bottom:1px solid #21262d;"><span style="color:#8b949e;">Punto de fusión</span><span>{tfus_txt}</span></div>'
            f'<div style="display:flex;justify-content:space-between;padding:7px 10px;border-bottom:1px solid #21262d;"><span style="color:#8b949e;">Punto de ebullición</span><span>{teb_txt}</span></div>'
            f'<div style="display:flex;justify-content:space-between;padding:7px 10px;border-bottom:1px solid #21262d;"><span style="color:#8b949e;">Densidad (ref.)</span><span>{rho_txt}</span></div>'
            f'<div style="display:flex;justify-content:space-between;padding:7px 10px;"><span style="color:#8b949e;">Electronegatividad</span><span>{en_txt}</span></div>'
            '</div>'
        )
        st.markdown(props_html, unsafe_allow_html=True)

        rep_elem = (
            f"# Ficha ChemVerify — {elem_activo['nombre']} ({elem_activo['simbolo']})\n"
            f"- Z: {elem_activo['z']} | Masa molar: {elem_activo['masa_mol']} g/mol\n"
            f"- Familia: {elem_activo['grupo']}\n"
            f"- Estado a {temp_c:g} °C ({temp_k:.2f} K): {estado_actual}\n"
            f"- Densidad (ref.): {rho_txt}\n"
            f"- Electronegatividad: {en_txt}\n"
            f"- T_fusión: {tfus_txt} | T_ebullición: {teb_txt}\n"
        )
        st.download_button(
            "Descargar ficha (.md)",
            rep_elem,
            file_name=f"elemento_{elem_activo['simbolo'].lower()}.md",
            use_container_width=True,
        )

    with col_grid:
        grid_map = {
            (e["periodo"], e["grupo_col"]): e
            for e in ELEMENTOS
            if e.get("periodo") and e.get("grupo_col")
        }
        max_fila = max((e.get("periodo", 7) for e in ELEMENTOS), default=7)

        for fila in range(1, max_fila + 1):
            if fila == 8:
                st.markdown('<div style="height:10px;"></div>', unsafe_allow_html=True)
            cols = st.columns(18, gap="small")
            for c_idx in range(18):
                e = grid_map.get((fila, c_idx + 1))
                if not e:
                    continue
                if cols[c_idx].button(
                    f"{e['z']}\n{e['simbolo']}",
                    key=f"pt_tile_{e['z']}",
                    use_container_width=True,
                ):
                    st.session_state["z_activo"] = e["z"]
                    st.rerun()

import streamlit as _st_sb
_st_sb.markdown("""
<style>
[data-testid="stSidebarCollapseButton"],
[data-testid="collapsedControl"] {
    position: fixed !important;
    top: 0.35rem !important;
    left: 0.35rem !important;
    z-index: 1001 !important;
}
[data-testid="stSidebarCollapseButton"] button,
[data-testid="collapsedControl"] button {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    width: 2rem !important;
    height: 2rem !important;
}
</style>
""", unsafe_allow_html=True)

import streamlit as _st_sb
_st_sb.markdown("""
<style>
[data-testid="stSidebarCollapseButton"],
[data-testid="collapsedControl"] {
    position: fixed !important;
    top: 0.35rem !important;
    left: 0.35rem !important;
    z-index: 1001 !important;
}
[data-testid="stSidebarCollapseButton"] button,
[data-testid="collapsedControl"] button {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    width: 2rem !important;
    height: 2rem !important;
}
</style>
""", unsafe_allow_html=True)
