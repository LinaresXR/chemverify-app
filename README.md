# ChemVerify

Calculadora y validador físico/dimensional para estudiantes de Ingeniería Química (CUCEI), enfocada en detectar errores de unidades, signos y supuestos termodinámicos antes de confiar en un resultado.

- Demo en vivo: https://chemverify-cucei.streamlit.app

## Módulos actuales (MVP)
- Gas Ideal (PV = nRT): Conversión explícita de temperatura a Kelvin antes de calcular volumen.
- Entropía Isocórica (ΔS): Verificación del signo físico ante enfriamiento o calentamiento a volumen constante.
- Expansión Adiabática: Cálculo de T2, ΔU y trabajo W reversible (Q = 0) con validación de gamma mayor que 1, más gráfica interactiva P–V en Plotly.

## Entorno y ejecución local
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    streamlit run app.py

## Pruebas unitarias
    pytest -v
