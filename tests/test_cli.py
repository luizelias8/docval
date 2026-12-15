import pytest

from docval.cli import main
from docval.cnpj import validar as validar_cnpj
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

def test_validar_cnpj_valido(capsys):
    codigo = main(['validar', '11.222.333/0001-81'])
    assert codigo == 0
    assert '11.222.333/0001-81: válido (CNPJ)' in capsys.readouterr().out

def test_validar_informa_o_tipo_detectado(capsys):
    codigo = main(['validar', '123.456.789-09', '11222333000181'])
    saida = capsys.readouterr().out
    assert codigo == 0
    assert '123.456.789-09: válido (CPF)' in saida
    assert '11222333000181: válido (CNPJ)' in saida

def test_validar_cnpj_invalido(capsys):
    codigo = main(['validar', '11.222.333/0001-80'])
    assert codigo == 1
    assert '11.222.333/0001-80: inválido' in capsys.readouterr().out

@pytest.mark.parametrize('documento', ['12345', '1234567890123', 'abc'])
def test_validar_tamanho_que_nao_e_cpf_nem_cnpj(documento, capsys):
    codigo = main(['validar', documento])
    assert codigo == 1
    assert f'{documento}: inválido' in capsys.readouterr().out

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

def test_gerar_cnpj(capsys):
    codigo = main(['gerar', '--tipo', 'cnpj', '-n', '3', '-f'])
    linhas = capsys.readouterr().out.splitlines()
    assert codigo == 0
    assert len(linhas) == 3
    assert all(validar_cnpj(c) and '/' in c for c in linhas)

def test_gerar_tipo_desconhecido_mostra_erro(capsys):
    with pytest.raises(SystemExit) as erro:
        main(['gerar', '--tipo', 'rg'])
    assert erro.value.code == 2
    erro_impresso = capsys.readouterr().err
    assert 'invalid choice' in erro_impresso and 'rg' in erro_impresso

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
