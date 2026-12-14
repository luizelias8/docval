import pytest

from docval.cpf import calcular_digitos, formatar, gerar, limpar, validar

# --- limpar ---

def test_limpar_remove_mascara():
    assert limpar('123.456.789-09') == '12345678909'

def test_limpar_remove_espacos_e_letras():
    assert limpar(' 123 456 789 09 abc') == '12345678909'


# --- calcular_digitos ---

@pytest.mark.parametrize('base, esperado', [
    ('123456789', '09'),
    ('529982247', '25'),
    ('000000001', '91'),
])
def test_calcular_digitos(base, esperado):
    assert calcular_digitos(base) == esperado


# --- validar ---

@pytest.mark.parametrize('cpf', [
    '123.456.789-09',
    '12345678909',
    '529.982.247-25',
])
def test_cpf_valido(cpf):
    assert validar(cpf) is True

@pytest.mark.parametrize('cpf', [
    '123.456.789-00',   # dígitos verificadores errados
    '123.456.789-90',   # dígitos verificadores invertidos
    '1234567890',       # 10 dígitos
    '123456789012',     # 12 dígitos
    '',                 # vazio
])
def test_cpf_invalido(cpf):
    assert validar(cpf) is False

@pytest.mark.parametrize('digito', '0123456789')
def test_sequencia_repetida_e_invalida(digito):
    assert validar(digito * 11) is False


# --- formatar ---

def test_formatar_aplica_mascara():
    assert formatar('12345678909') == '123.456.789-09'

def test_formatar_cpf_ja_formatado():
    assert formatar('123.456.789-09') == '123.456.789-09'

@pytest.mark.parametrize('cpf', ['123', '123456789012', ''])
def test_formatar_tamanho_errado_levanta_erro(cpf):
    with pytest.raises(ValueError, match='11 dígitos'):
        formatar(cpf)


# --- gerar ---
# Não dá para saber o valor exato (é aleatório), então testamos propriedades.

def test_gerar_retorna_cpf_valido():
    for _ in range(100):
        assert validar(gerar())

def test_gerar_sem_mascara_tem_11_digitos():
    cpf = gerar()
    assert len(cpf) == 11 and cpf.isdigit()

def test_gerar_formatado_tem_mascara():
    cpf = gerar(formatado=True)
    assert len(cpf) == 14
    assert cpf[3] == '.' and cpf[7] == '.' and cpf[11] == '-'

def test_gerar_descarta_sequencia_repetida(monkeypatch):
    # Se o sorteio produzir uma base como 555555555, gerar() precisa descartá-la
    # e sortear de novo. Como isso quase nunca acontece por acaso, substituímos
    # random.randint por uma versão "viciada" que devolve números escolhidos:
    # primeiro nove 5 (base repetida, deve ser descartada), depois 1 a 9.
    sorteios = iter([5] * 9 + [1, 2, 3, 4, 5, 6, 7, 8, 9])
    monkeypatch.setattr('docval.cpf.random.randint', lambda a, b: next(sorteios))

    assert gerar() == '12345678909'
