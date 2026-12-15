"""Validação, formatação e geração de números de CNPJ."""

import random

from docval.cpf import limpar

TAMANHO_CNPJ = 14

# Pesos usados no cálculo de cada dígito verificador
PESOS_PRIMEIRO_DIGITO = (5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)
PESOS_SEGUNDO_DIGITO = (6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)


def calcular_digitos(base: str) -> str:
    """
    Calcula os dois dígitos verificadores a partir dos 12 primeiros dígitos.

    Mesma ideia do CPF (soma ponderada e resto da divisão por 11),
    mas com 12 dígitos de base e pesos diferentes.

    >>> calcular_digitos('112223330001')
    '81'
    """
    digitos = base
    for pesos in (PESOS_PRIMEIRO_DIGITO, PESOS_SEGUNDO_DIGITO):
        soma = sum(int(d) * peso for d, peso in zip(digitos, pesos))
        resto = soma % 11
        digitos += '0' if resto < 2 else str(11 - resto)
    return digitos[-2:]


def validar(cnpj: str) -> bool:
    """
    Indica se o CNPJ é válido. Aceita com ou sem máscara.

    >>> validar('11.222.333/0001-81')
    True
    >>> validar('11.111.111/1111-11')
    False
    """
    numeros = limpar(cnpj)

    if len(numeros) != TAMANHO_CNPJ:
        return False

    if numeros == numeros[0] * TAMANHO_CNPJ:
        return False

    return calcular_digitos(numeros[:12]) == numeros[12:]


def formatar(cnpj: str) -> str:
    """
    Aplica a máscara 00.000.000/0000-00.

    >>> formatar('11222333000181')
    '11.222.333/0001-81'
    """
    numeros = limpar(cnpj)
    if len(numeros) != TAMANHO_CNPJ:
        raise ValueError(f'CNPJ deve ter {TAMANHO_CNPJ} dígitos, recebido: {cnpj!r}')
    return f'{numeros[:2]}.{numeros[2:5]}.{numeros[5:8]}/{numeros[8:12]}-{numeros[12:]}'


def gerar(formatado: bool = False) -> str:
    """Gera um CNPJ válido aleatório (para testes), sempre de matriz (filial 0001)."""
    # 8 dígitos da raiz (a empresa) + 0001 (número da matriz).
    # Com o 0001 no meio, nunca sai uma sequência repetida como 11111111111111.
    raiz = ''.join(str(random.randint(0, 9)) for _ in range(8))
    base = raiz + '0001'
    cnpj = base + calcular_digitos(base)
    return formatar(cnpj) if formatado else cnpj
