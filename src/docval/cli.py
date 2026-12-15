"""Interface de linha de comando do docval."""

import argparse
import sys

from docval import cnpj, cpf

# Cada tipo de documento e o módulo que sabe tratá-lo
MODULOS = {'cpf': cpf, 'cnpj': cnpj}


def criar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='docval',
        description='Valida e gera números de CPF e CNPJ.',
    )
    subparsers = parser.add_subparsers(dest='comando', required=True)

    p_validar = subparsers.add_parser('validar', help='valida um ou mais CPFs/CNPJs')
    p_validar.add_argument(
        'documentos', nargs='+', metavar='DOCUMENTO',
        help='CPF ou CNPJ, com ou sem máscara (o tipo é detectado pela quantidade de dígitos)',
    )

    p_gerar = subparsers.add_parser('gerar', help='gera CPFs ou CNPJs válidos para testes')
    p_gerar.add_argument('-t', '--tipo', choices=MODULOS, default='cpf', help='tipo de documento (padrão: cpf)')
    p_gerar.add_argument('-n', '--quantidade', type=int, default=1, help='quantos gerar (padrão: 1)')
    p_gerar.add_argument('-f', '--formatado', action='store_true', help='gera com máscara')

    return parser


def detectar_tipo(documento: str) -> str | None:
    """Retorna 'cpf' ou 'cnpj' pela quantidade de dígitos, ou None se não for nenhum dos dois."""
    tamanho = len(cpf.limpar(documento))
    if tamanho == cpf.TAMANHO_CPF:
        return 'cpf'
    if tamanho == cnpj.TAMANHO_CNPJ:
        return 'cnpj'
    return None


def comando_validar(documentos: list[str]) -> int:
    """Imprime o resultado de cada documento. Retorna 0 se todos forem válidos, 1 caso contrário."""
    todos_validos = True
    for documento in documentos:
        tipo = detectar_tipo(documento)
        valido = tipo is not None and MODULOS[tipo].validar(documento)
        todos_validos = todos_validos and valido
        if valido:
            print(f'{documento}: válido ({tipo.upper()})')
        else:
            print(f'{documento}: inválido')
    return 0 if todos_validos else 1


def comando_gerar(tipo: str, quantidade: int, formatado: bool) -> int:
    if quantidade < 1:
        print('erro: a quantidade deve ser maior que zero', file=sys.stderr)
        return 2
    for _ in range(quantidade):
        print(MODULOS[tipo].gerar(formatado=formatado))
    return 0


def main(argv: list[str] | None = None) -> int:
    args = criar_parser().parse_args(argv)

    if args.comando == 'validar':
        return comando_validar(args.documentos)
    return comando_gerar(args.tipo, args.quantidade, args.formatado)


if __name__ == '__main__':
    sys.exit(main())
