import pytest
from src.calculadora import CalculadoraCientifica

def test_soma():
    calc = CalculadoraCientifica()
    assert calc.somar(2, 3) == 5

def test_subtracao():
    calc = CalculadoraCientifica()
    assert calc.subtrair(5, 2) == 3

def test_multiplicacao():
    calc = CalculadoraCientifica()
    assert calc.multiplicar(3, 4) == 12

def test_divisao():
    calc = CalculadoraCientifica()
    assert calc.dividir(10, 2) == 5

def test_divisao_por_zero():
    calc = CalculadoraCientifica()
    with pytest.raises(ValueError):
        calc.dividir(10, 0)

def test_potencia():
    calc = CalculadoraCientifica()
    assert calc.potencia(2, 3) == 8

def test_raiz():
    calc = CalculadoraCientifica()
    assert calc.raiz(25) == 5
