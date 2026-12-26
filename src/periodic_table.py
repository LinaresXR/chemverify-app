"""Datos y búsqueda de propiedades físicas y químicas de elementos."""

ELEMENTOS: list[dict] = [
    {"z": 1, "simbolo": "H", "nombre": "Hidrógeno", "grupo": "No metal", "periodo": 1, "grupo_col": 1, "masa_mol": 1.008, "en": 2.20, "rho_kg_m3": 0.08988, "t_fus_k": 13.99, "t_eb_k": 20.27, "estado_25c": "Gas"},
    {"z": 2, "simbolo": "He", "nombre": "Helio", "grupo": "Gas noble", "periodo": 1, "grupo_col": 18, "masa_mol": 4.0026, "en": None, "rho_kg_m3": 0.1786, "t_fus_k": 0.95, "t_eb_k": 4.22, "estado_25c": "Gas"},
    {"z": 3, "simbolo": "Li", "nombre": "Litio", "grupo": "Metal alcalino", "periodo": 2, "grupo_col": 1, "masa_mol": 6.94, "en": 0.98, "rho_kg_m3": 534.0, "t_fus_k": 453.65, "t_eb_k": 1603.0, "estado_25c": "Sólido"},
    {"z": 4, "simbolo": "Be", "nombre": "Berilio", "grupo": "Alcalinotérreo", "periodo": 2, "grupo_col": 2, "masa_mol": 9.0122, "en": 1.57, "rho_kg_m3": 1850.0, "t_fus_k": 1560.0, "t_eb_k": 2742.0, "estado_25c": "Sólido"},
    {"z": 5, "simbolo": "B", "nombre": "Boro", "grupo": "Metaloide", "periodo": 2, "grupo_col": 13, "masa_mol": 10.81, "en": 2.04, "rho_kg_m3": 2340.0, "t_fus_k": 2349.0, "t_eb_k": 4200.0, "estado_25c": "Sólido"},
    {"z": 6, "simbolo": "C", "nombre": "Carbono", "grupo": "No metal", "periodo": 2, "grupo_col": 14, "masa_mol": 12.011, "en": 2.55, "rho_kg_m3": 2267.0, "t_fus_k": 3823.0, "t_eb_k": 4098.0, "estado_25c": "Sólido"},
    {"z": 7, "simbolo": "N", "nombre": "Nitrógeno", "grupo": "No metal", "periodo": 2, "grupo_col": 15, "masa_mol": 14.007, "en": 3.04, "rho_kg_m3": 1.2506, "t_fus_k": 63.15, "t_eb_k": 77.36, "estado_25c": "Gas"},
    {"z": 8, "simbolo": "O", "nombre": "Oxígeno", "grupo": "No metal", "periodo": 2, "grupo_col": 16, "masa_mol": 15.999, "en": 3.44, "rho_kg_m3": 1.429, "t_fus_k": 54.36, "t_eb_k": 90.20, "estado_25c": "Gas"},
    {"z": 9, "simbolo": "F", "nombre": "Flúor", "grupo": "Halógeno", "periodo": 2, "grupo_col": 17, "masa_mol": 18.998, "en": 3.98, "rho_kg_m3": 1.696, "t_fus_k": 53.48, "t_eb_k": 85.03, "estado_25c": "Gas"},
    {"z": 10, "simbolo": "Ne", "nombre": "Neón", "grupo": "Gas noble", "periodo": 2, "grupo_col": 18, "masa_mol": 20.180, "en": None, "rho_kg_m3": 0.9002, "t_fus_k": 24.56, "t_eb_k": 27.10, "estado_25c": "Gas"},
    {"z": 11, "simbolo": "Na", "nombre": "Sodio", "grupo": "Metal alcalino", "periodo": 3, "grupo_col": 1, "masa_mol": 22.990, "en": 0.93, "rho_kg_m3": 968.0, "t_fus_k": 370.94, "t_eb_k": 1156.09, "estado_25c": "Sólido"},
    {"z": 12, "simbolo": "Mg", "nombre": "Magnesio", "grupo": "Alcalinotérreo", "periodo": 3, "grupo_col": 2, "masa_mol": 24.305, "en": 1.31, "rho_kg_m3": 1738.0, "t_fus_k": 923.0, "t_eb_k": 1363.0, "estado_25c": "Sólido"},
    {"z": 13, "simbolo": "Al", "nombre": "Aluminio", "grupo": "Metal postransición", "periodo": 3, "grupo_col": 13, "masa_mol": 26.982, "en": 1.61, "rho_kg_m3": 2700.0, "t_fus_k": 933.47, "t_eb_k": 2743.0, "estado_25c": "Sólido"},
    {"z": 14, "simbolo": "Si", "nombre": "Silicio", "grupo": "Metaloide", "periodo": 3, "grupo_col": 14, "masa_mol": 28.085, "en": 1.90, "rho_kg_m3": 2329.0, "t_fus_k": 1687.0, "t_eb_k": 3538.0, "estado_25c": "Sólido"},
    {"z": 15, "simbolo": "P", "nombre": "Fósforo", "grupo": "No metal", "periodo": 3, "grupo_col": 15, "masa_mol": 30.974, "en": 2.19, "rho_kg_m3": 1823.0, "t_fus_k": 317.3, "t_eb_k": 553.7, "estado_25c": "Sólido"},
    {"z": 16, "simbolo": "S", "nombre": "Azufre", "grupo": "No metal", "periodo": 3, "grupo_col": 16, "masa_mol": 32.06, "en": 2.58, "rho_kg_m3": 2070.0, "t_fus_k": 388.36, "t_eb_k": 717.8, "estado_25c": "Sólido"},
    {"z": 17, "simbolo": "Cl", "nombre": "Cloro", "grupo": "Halógeno", "periodo": 3, "grupo_col": 17, "masa_mol": 35.45, "en": 3.16, "rho_kg_m3": 3.214, "t_fus_k": 171.6, "t_eb_k": 239.11, "estado_25c": "Gas"},
    {"z": 18, "simbolo": "Ar", "nombre": "Argón", "grupo": "Gas noble", "periodo": 3, "grupo_col": 18, "masa_mol": 39.948, "en": None, "rho_kg_m3": 1.784, "t_fus_k": 83.81, "t_eb_k": 87.30, "estado_25c": "Gas"},
    {"z": 19, "simbolo": "K", "nombre": "Potasio", "grupo": "Metal alcalino", "periodo": 4, "grupo_col": 1, "masa_mol": 39.098, "en": 0.82, "rho_kg_m3": 862.0, "t_fus_k": 336.7, "t_eb_k": 1032.0, "estado_25c": "Sólido"},
    {"z": 20, "simbolo": "Ca", "nombre": "Calcio", "grupo": "Alcalinotérreo", "periodo": 4, "grupo_col": 2, "masa_mol": 40.078, "en": 1.00, "rho_kg_m3": 1550.0, "t_fus_k": 1115.0, "t_eb_k": 1757.0, "estado_25c": "Sólido"},
    {"z": 26, "simbolo": "Fe", "nombre": "Hierro", "grupo": "Metal de transición", "periodo": 4, "grupo_col": 8, "masa_mol": 55.845, "en": 1.83, "rho_kg_m3": 7874.0, "t_fus_k": 1811.0, "t_eb_k": 3134.0, "estado_25c": "Sólido"},
    {"z": 29, "simbolo": "Cu", "nombre": "Cobre", "grupo": "Metal de transición", "periodo": 4, "grupo_col": 11, "masa_mol": 63.546, "en": 1.90, "rho_kg_m3": 8960.0, "t_fus_k": 1357.77, "t_eb_k": 2835.0, "estado_25c": "Sólido"},
    {"z": 30, "simbolo": "Zn", "nombre": "Zinc", "grupo": "Metal de transición", "periodo": 4, "grupo_col": 12, "masa_mol": 65.38, "en": 1.65, "rho_kg_m3": 7140.0, "t_fus_k": 692.68, "t_eb_k": 1180.0, "estado_25c": "Sólido"},
    {"z": 35, "simbolo": "Br", "nombre": "Bromo", "grupo": "Halógeno", "periodo": 4, "grupo_col": 17, "masa_mol": 79.904, "en": 2.96, "rho_kg_m3": 3102.8, "t_fus_k": 265.8, "t_eb_k": 332.0, "estado_25c": "Líquido"},
    {"z": 47, "simbolo": "Ag", "nombre": "Plata", "grupo": "Metal de transición", "periodo": 5, "grupo_col": 11, "masa_mol": 107.868, "en": 1.93, "rho_kg_m3": 10490.0, "t_fus_k": 1234.93, "t_eb_k": 2435.0, "estado_25c": "Sólido"},
    {"z": 53, "simbolo": "I", "nombre": "Yodo", "grupo": "Halógeno", "periodo": 5, "grupo_col": 17, "masa_mol": 126.904, "en": 2.66, "rho_kg_m3": 4933.0, "t_fus_k": 386.85, "t_eb_k": 457.4, "estado_25c": "Sólido"},
    {"z": 78, "simbolo": "Pt", "nombre": "Platino", "grupo": "Metal de transición", "periodo": 6, "grupo_col": 10, "masa_mol": 195.084, "en": 2.28, "rho_kg_m3": 21450.0, "t_fus_k": 2041.4, "t_eb_k": 4098.0, "estado_25c": "Sólido"},
    {"z": 79, "simbolo": "Au", "nombre": "Oro", "grupo": "Metal de transición", "periodo": 6, "grupo_col": 11, "masa_mol": 196.967, "en": 2.54, "rho_kg_m3": 19300.0, "t_fus_k": 1337.33, "t_eb_k": 3243.0, "estado_25c": "Sólido"},
    {"z": 80, "simbolo": "Hg", "nombre": "Mercurio", "grupo": "Metal de transición", "periodo": 6, "grupo_col": 12, "masa_mol": 200.592, "en": 2.00, "rho_kg_m3": 13534.0, "t_fus_k": 234.32, "t_eb_k": 629.88, "estado_25c": "Líquido"},
]


def buscar_elemento(consulta: str) -> dict | None:
    """Busca un elemento por símbolo, nombre o número atómico."""
    q = consulta.strip().lower()
    if not q:
        return None
    for elem in ELEMENTOS:
        if (
            elem["simbolo"].lower() == q
            or elem["nombre"].lower() == q
            or str(elem["z"]) == q
        ):
            return elem
    return None


def estado_en_temperatura(elem: dict, t_k: float) -> str:
    """Estima el estado de agregación a presión atmosférica según T_fus y T_eb."""
    t_fus = elem.get("t_fus_k")
    t_eb = elem.get("t_eb_k")
    if t_fus is None or t_eb is None:
        return "Desconocido"
    if t_k < t_fus:
        return "Sólido"
    if t_k < t_eb:
        return "Líquido"
    return "Gas"
