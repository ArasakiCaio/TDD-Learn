# implementação de testes em Python com o framework pytest

import pytest

def fatorial(x):  
    '''
    Calcula o fatorial de um número natural (x!)
    '''

    if x < 0:
        raise ValueError("Valor inválido")

    fat = 1
    for i in range(1,x+1):
        fat *= i
    return fat

# def test_01():
#     # assert fatorial(entrada) == saida_esperada
#     assert fatorial(0) == 1

# def test_02():
#     assert fatorial(1) == 1
  
# def test_03():
#     assert fatorial(4) == 24
    
# def test_04():
#     assert fatorial(5) == 120

# def test_05():
#     with pytest.raises(ValueError):
#         fatorial(-1)

@pytest.mark.parametrize("entrada, saida", [
    (1, 1),
    (2, 2),
    (4,24),
    (5,120)
])

def test_valoresValidos(entrada, saida):
    assert fatorial(entrada) == saida

def test_valorInvalido():
    with pytest.raises(ValueError):
        fatorial(-1)