# ChemVerify

Calculadora y validador físico/dimensional para Ingeniería Química (CUCEI), enfocada en detectar errores de unidades, signos y supuestos termodinámicos antes de confiar en un resultado.

- Demo en vivo: https://chemverify-cucei.streamlit.app

## Módulos
- **Gas Ideal (PV = nRT):** Conversión dimensional con `Pint`, normalización a `atm`/`K` y descarga de reporte Markdown.
- **Entropía Isocórica (ΔS):** Validación del signo físico al calentar o enfriar a volumen constante, con reporte `.md`.
- **Expansión Adiabática:** Cálculo de `T2`, `ΔU` y `W` reversible (`Q = 0`), selector de `γ` (monoatómico/diatómico), gráfica interactiva `P–V` en Plotly y reporte `.md`.
- **Temperatura Adiabática de Llama:** Estimación simplificada de `T_ad` para combustión completa con aire y exceso de aire, con reporte `.md`.

## Entorno y ejecución local
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    streamlit run app.py

## Pruebas unitarias
    pytest -v
