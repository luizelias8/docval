"""Interface de linha de comando do docval."""

import argparse
import sys

from docval import cpf


def criar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='docval',
        description='Valida e gera números de CPF.',
    )
    subparsers = parser.add_subparsers(dest='comando', required=True)

    p_validar = subparsers.add_parser('validar', help='valida um ou mais CPFs')
    p_validar.add_argument('cpfs', nargs='+', metavar='CPF', help='CPF com ou sem máscara')

    p_gerar = subparsers.add_parser('gerar', help='gera CPFs válidos para testes')
    p_gerar.add_argument('-n', '--quantidade', type=int, default=1, help='quantos CPFs gerar (padrão: 1)')
    p_gerar.add_argument('-f', '--formatado', action='store_true', help='gera com máscara 000.000.000-00')

    return parser


def comando_validar(cpfs: list[str]) -> int:
    """Imprime o resultado de cada CPF. Retorna 0 se todos forem válidos, 1 caso contrário."""
    todos_validos = True
    for numero in cpfs:
        valido = cpf.validar(numero)
        todos_validos = todos_validos and valido
        print(f'{numero}: {"válido" if valido else "inválido"}')
    return 0 if todos_validos else 1


def comando_gerar(quantidade: int, formatado: bool) -> int:
    if quantidade < 1:
        print('erro: a quantidade deve ser maior que zero', file=sys.stderr)
        return 2
    for _ in range(quantidade):
        print(cpf.gerar(formatado=formatado))
    return 0


def main(argv: list[str] | None = None) -> int:
    args = criar_parser().parse_args(argv)

    if args.comando == 'validar':
        return comando_validar(args.cpfs)
    return comando_gerar(args.quantidade, args.formatado)


if __name__ == '__main__':
    sys.exit(main())
