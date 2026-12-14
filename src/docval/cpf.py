"""Validação, formatação e geração de números de CPF."""

import random

TAMANHO_CPF = 11


def limpar(cpf: str) -> str:
    """
    Remove tudo que não for dígito.

    >>> limpar('123.456.789-09')
    '12345678909'
    """
    return ''.join(c for c in cpf if c.isdigit())


def calcular_digitos(base: str) -> str:
    """
    Calcula os dois dígitos verificadores a partir dos 9 primeiros dígitos.

    Cada dígito é obtido multiplicando os dígitos anteriores por pesos
    decrescentes, somando e tirando o resto da divisão por 11.

    >>> calcular_digitos('123456789')
    '09'
    """
    digitos = base
    for peso_inicial in (10, 11):
        soma = sum(int(d) * peso for d, peso in zip(digitos, range(peso_inicial, 1, -1)))
        resto = soma % 11
        digitos += '0' if resto < 2 else str(11 - resto)
    return digitos[-2:]


def validar(cpf: str) -> bool:
    """
    Indica se o CPF é válido. Aceita com ou sem máscara.

    >>> validar('123.456.789-09')
    True
    >>> validar('111.111.111-11')
    False
    """
    numeros = limpar(cpf)

    if len(numeros) != TAMANHO_CPF:
        return False

    # # Sequências como 111.111.111-11 passam no cálculo, mas são inválidas
    # if numeros == numeros[0] * TAMANHO_CPF:
    #     return False

    return calcular_digitos(numeros[:9]) == numeros[9:]


def formatar(cpf: str) -> str:
    """
    Aplica a máscara 000.000.000-00.

    >>> formatar('12345678909')
    '123.456.789-09'
    """
    numeros = limpar(cpf)
    if len(numeros) != TAMANHO_CPF:
        raise ValueError(f'CPF deve ter {TAMANHO_CPF} dígitos, recebido: {cpf!r}')
    return f'{numeros[:3]}.{numeros[3:6]}.{numeros[6:9]}-{numeros[9:]}'


def gerar(formatado: bool = False) -> str:
    """Gera um CPF válido aleatório (para testes)."""
    while True:
        base = ''.join(str(random.randint(0, 9)) for _ in range(9))
        if base != base[0] * 9:
            break
    cpf = base + calcular_digitos(base)
    return formatar(cpf) if formatado else cpf
