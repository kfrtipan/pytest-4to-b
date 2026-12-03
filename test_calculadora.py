import pytest

from calculadora import suma, resta, multiplicar, dividir

def test_suma():
    assert suma(2,4)==6

def test_resta():
    assert resta(4,2)==2

def test_multiplicar():
    assert multiplicar(2,4)==8

def test_dividir():
    assert dividir(8,4)==2