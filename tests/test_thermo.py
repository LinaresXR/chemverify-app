import pytest
from src.thermo import (
    celsius_a_kelvin,
    gas_ideal_volumen,
    delta_s_isocorico,
    expansion_adiabatica,
    temperatura_adiabatica_llama,
)


def test_celsius_a_kelvin():
    assert celsius_a_kelvin(25.0) == pytest.approx(298.15, rel=1e-4)
    with pytest.raises(ValueError):
        celsius_a_kelvin(-300.0)


def test_gas_ideal_volumen():
    t_k, v_l = gas_ideal_volumen(2.0, 25.0, 1.5)
    assert t_k == pytest.approx(298.15, rel=1e-4)
    assert v_l == pytest.approx(32.62, abs=0.05)
    with pytest.raises(ValueError):
        gas_ideal_volumen(2.0, 25.0, 0.0)


def test_delta_s_isocorico_enfriamiento():
    ds = delta_s_isocorico(3.0, 500.0, 300.0)
    assert ds == pytest.approx(-19.11, abs=0.1)


def test_expansion_adiabatica():
    t2, du, w = expansion_adiabatica(2.0, 400.0, 10.0, 30.0)
    assert t2 < 400.0
    assert du == pytest.approx(w, rel=1e-6)
    assert w < 0
    with pytest.raises(ValueError):
        expansion_adiabatica(2.0, 400.0, 10.0, 30.0, gamma=1.0)


def test_temperatura_adiabatica_llama():
    t_est = temperatura_adiabatica_llama("Metano (CH4)", t_inicial_k=298.15, exceso_aire_pct=0.0)
    assert t_est > 1800.0
    t_exceso = temperatura_adiabatica_llama("Metano (CH4)", t_inicial_k=298.15, exceso_aire_pct=50.0)
    assert t_exceso < t_est
