import pytest

# Especificação:
# "Função para verificar se um determinado ano entre 1 e 9999 é bissexto."

def eh_bissexto(a):

    if a < 1 or a > 9999:
        raise ValueError("Ano inválido")

    if a % 400 == 0:
        return True

    if a % 100 == 0:
        return False

    return a % 4 == 0
    


# def test_01():
#    with pytest.raises(ValueError):
#        eh_bissexto(0)

# def test_02():
#     with pytest.raises(ValueError):
#         eh_bissexto(10000)

# def test_03():
#     assert eh_bissexto(1) == False

# def test_04():
#     assert eh_bissexto(9999) == False

# def test_05():
#     assert eh_bissexto(4) == True

# def test_06():
#     assert eh_bissexto(1600) == True

# def test_07():
#     assert eh_bissexto(1700) == False

# def test_08():
#     assert eh_bissexto(1800) == False

# def test_09():
#     assert eh_bissexto(2000) == True
    
@pytest.mark.parametrize("entrada, saida", [
    (1, False),
    (9999, False),
    (4, True),
    (1600, True),
    (1700, False),
    (1800, False),
    (2000, True)
])

def test_valoresValidos(entrada, saida):
    assert eh_bissexto(entrada) == saida
