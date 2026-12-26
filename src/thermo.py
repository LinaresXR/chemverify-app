"""Cálculos termodinámicos con validación física para ChemVerify."""

import math

R_L_ATM = 0.08206   # L * atm / (mol * K)
R_J_MOL_K = 8.314   # J / (mol * K)


def celsius_a_kelvin(temp_c: float) -> float:
    temp_k = temp_c + 273.15
    if temp_k <= 0:
        raise ValueError("La temperatura absoluta debe ser mayor que 0 K.")
    return temp_k


def gas_ideal_volumen(n_moles: float, temp_c: float, presion_atm: float) -> tuple[float, float]:
    """Retorna (T_K, V_L) usando PV = nRT."""
    if n_moles <= 0:
        raise ValueError("El número de moles debe ser mayor que 0.")
    if presion_atm <= 0:
        raise ValueError("La presión debe ser mayor que 0 atm.")
    t_k = celsius_a_kelvin(temp_c)
    v_l = (n_moles * R_L_ATM * t_k) / presion_atm
    return t_k, v_l


def delta_s_isocorico(n_moles: float, t1_k: float, t2_k: float, cv_factor: float = 1.5) -> float:
    """Retorna Delta S (J/K) para gas ideal a volumen constante."""
    if n_moles <= 0:
        raise ValueError("El número de moles debe ser mayor que 0.")
    if t1_k <= 0 or t2_k <= 0:
        raise ValueError("Las temperaturas absolutas deben ser mayores que 0 K.")
    cv_m = cv_factor * R_J_MOL_K
    return n_moles * cv_m * math.log(t2_k / t1_k)


def expansion_adiabatica(
    n_moles: float,
    t1_k: float,
    v1_l: float,
    v2_l: float,
    gamma: float = 5.0 / 3.0,
) -> tuple[float, float, float]:
    """Retorna (T2_K, Delta_U_J, W_J) para expansión adiabática reversible (Q = 0)."""
    if n_moles <= 0:
        raise ValueError("El número de moles debe ser mayor que 0.")
    if t1_k <= 0 or v1_l <= 0 or v2_l <= 0:
        raise ValueError("T1, V1 y V2 deben ser mayores que 0.")
    if gamma <= 1.0:
        raise ValueError("gamma (Cp/Cv) debe ser mayor que 1.")

    t2_k = t1_k * ((v1_l / v2_l) ** (gamma - 1.0))
    cv_m = R_J_MOL_K / (gamma - 1.0)
    delta_u_j = n_moles * cv_m * (t2_k - t1_k)
    trabajo_j = delta_u_j  # Q = 0 => Delta U = W
    return t2_k, delta_u_j, trabajo_j


COMBUSTIBLES_ESTANDAR = {
    "Metano (CH4)": {"delta_h_comb_kj_mol": -802.3, "cp_gases_j_mol_k": 44.0},
    "Etanol (C2H5OH)": {"delta_h_comb_kj_mol": -1234.8, "cp_gases_j_mol_k": 52.0},
    "Propano (C3H8)": {"delta_h_comb_kj_mol": -2044.0, "cp_gases_j_mol_k": 68.0},
}


def temperatura_adiabatica_llama(
    combustible: str,
    t_inicial_k: float = 298.15,
    exceso_aire_pct: float = 0.0,
) -> float:
    """Estima T_ad (K) simplificada para combustión completa con aire (Q = 0)."""
    if combustible not in COMBUSTIBLES_ESTANDAR:
        raise ValueError(f"Combustible no soportado: {combustible}")
    if t_inicial_k <= 0:
        raise ValueError("La temperatura inicial debe ser mayor que 0 K.")
    if exceso_aire_pct < 0:
        raise ValueError("El exceso de aire no puede ser negativo.")

    datos = COMBUSTIBLES_ESTANDAR[combustible]
    q_liberado_j = abs(datos["delta_h_comb_kj_mol"]) * 1000.0
    factor_dilucion = 1.0 + (exceso_aire_pct / 100.0) * 0.35
    cp_efectivo = datos["cp_gases_j_mol_k"] * factor_dilucion
    return t_inicial_k + (q_liberado_j / cp_efectivo)
