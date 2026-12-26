from src.periodic_table import buscar_elemento


def test_buscar_por_simbolo():
    o = buscar_elemento("O")
    assert o is not None
    assert o["z"] == 8
    assert o["masa_mol"] == 15.999


def test_buscar_por_numero_atomico():
    fe = buscar_elemento("26")
    assert fe is not None
    assert fe["simbolo"] == "Fe"


def test_elemento_inexistente():
    assert buscar_elemento("Xx") is None
