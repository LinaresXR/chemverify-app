"""Conversión y validación dimensional con Pint para ChemVerify."""

import pint

ureg = pint.UnitRegistry()
Q_ = ureg.Quantity


def convertir_temperatura_a_kelvin(valor: float, unidad: str) -> float:
    """Convierte temperatura (°C, °F, K, R) a Kelvin absolutos y valida T > 0 K."""
    unidad_limpia = unidad.strip()
    if unidad_limpia in {"°C", "degC", "C"}:
        q = Q_(valor, ureg.degC)
    elif unidad_limpia in {"°F", "degF", "F"}:
        q = Q_(valor, ureg.degF)
    elif unidad_limpia in {"K", "kelvin"}:
        q = Q_(valor, ureg.kelvin)
    elif unidad_limpia in {"R", "degR", "rankine"}:
        q = Q_(valor, ureg.degR)
    else:
        raise ValueError(f"Unidad de temperatura no soportada: {unidad}")

    t_k = float(q.to(ureg.kelvin).magnitude)
    if t_k <= 0:
        raise ValueError("La temperatura absoluta debe ser mayor que 0 K.")
    return t_k


def convertir_cantidad(valor: float, unidad_origen: str, unidad_destino: str) -> float:
    """Convierte magnitudes compatibles (presión, volumen, energía) con chequeo dimensional."""
    q_origen = Q_(valor, unidad_origen)
    q_destino = Q_(1.0, unidad_destino)
    if q_origen.dimensionality != q_destino.dimensionality:
        raise ValueError(
            f"Incompatibilidad dimensional: no se puede convertir de "
            f"{q_origen.dimensionality} a {q_destino.dimensionality}."
        )
    return float(q_origen.to(unidad_destino).magnitude)
