import pytest

from docval.cli import main
from docval.cpf import validar


def test_validar_cpf_valido(capsys):
    codigo = main(['validar', '123.456.789-09'])
    assert codigo == 0
    assert '123.456.789-09: válido' in capsys.readouterr().out

def test_validar_cpf_invalido(capsys):
    codigo = main(['validar', '123.456.789-00'])
    assert codigo == 1
    assert '123.456.789-00: inválido' in capsys.readouterr().out

def test_validar_varios_com_um_invalido_retorna_1(capsys):
    codigo = main(['validar', '123.456.789-09', '111.111.111-11'])
    saida = capsys.readouterr().out
    assert codigo == 1
    assert 'válido' in saida and 'inválido' in saida

def test_gerar_um(capsys):
    codigo = main(['gerar'])
    linhas = capsys.readouterr().out.splitlines()
    assert codigo == 0
    assert len(linhas) == 1
    assert validar(linhas[0])

def test_gerar_varios_formatados(capsys):
    codigo = main(['gerar', '-n', '5', '--formatado'])
    linhas = capsys.readouterr().out.splitlines()
    assert codigo == 0
    assert len(linhas) == 5
    assert all(validar(c) and '-' in c for c in linhas)

@pytest.mark.parametrize('quantidade', ['0', '-3'])
def test_gerar_quantidade_invalida_retorna_erro(quantidade, capsys):
    codigo = main(['gerar', '-n', quantidade])
    saida = capsys.readouterr()
    assert codigo == 2
    assert saida.out == ''  # nenhum CPF gerado
    assert 'a quantidade deve ser maior que zero' in saida.err

def test_sem_subcomando_mostra_erro():
    with pytest.raises(SystemExit) as erro:
        main([])
    assert erro.value.code == 2
