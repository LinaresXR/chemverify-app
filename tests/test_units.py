import pytest
from src.units import convertir_temperatura_a_kelvin, convertir_cantidad


def test_temperatura_a_kelvin():
    assert convertir_temperatura_a_kelvin(25.0, "°C") == pytest.approx(298.15, rel=1e-4)
    with pytest.raises(ValueError):
        convertir_temperatura_a_kelvin(-300.0, "°C")


def test_conversion_compatible():
    assert convertir_cantidad(1.0, "atm", "bar") == pytest.approx(1.01325, rel=1e-4)


def test_incompatibilidad_dimensional():
    with pytest.raises(ValueError):
        convertir_cantidad(10.0, "liter", "pascal")
