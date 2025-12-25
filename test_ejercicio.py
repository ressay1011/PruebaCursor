# test_ejercicio.py

from ejercicio import calcular_primos

def test_calcular_primos_small_number():
    assert calcular_primos(1) == [2]
    assert calcular_primos(2) == [2, 3]
    assert calcular_primos(5) == [2, 3, 5, 7, 11]

def test_calcular_primos_zero():
    assert calcular_primos(0) == []

def test_calcular_primos_negative_number():
    assert calcular_primos(-1) == []

def test_calcular_primos_large_number():
    # Test with a slightly larger number to ensure correctness
    assert calcular_primos(10) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]