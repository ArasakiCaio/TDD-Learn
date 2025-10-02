import pytest

'''
Um programa chamado FizzBuzz faz o seguinte: dado um
número inteiro n, retorna a string formada pelo próprio número.
● Se o número for divisível por 3, usa "Fizz" em vez do
número;
● se o número for divisível por 5, usa "Buzz" em vez do
número; e
● se o número for divisível por ambos, 3 e 5, usa "FizzBuzz"
em vez do número.
'''


def fizzBuzz(n):
    if n % 3 == 0:
        if n % 5 == 0:
            return "FizzBuzz"
        return "Fizz"
    
    if n % 5 == 0:
        return "Buzz"

    return str(n)

@pytest.mark.parametrize("entrada, saida", [
    (1,"1"),
    (2, "2"),
    (3, "Fizz"),
    (5, "Buzz"),
    (9, "Fizz"),
    (10, "Buzz"),
    (15, "FizzBuzz")
])

def test_valoresValidos(entrada, saida):
    assert fizzBuzz(entrada) == saida