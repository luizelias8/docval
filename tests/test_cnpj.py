import pytest

from docval.cnpj import calcular_digitos, formatar, gerar, validar

# --- calcular_digitos ---

@pytest.mark.parametrize('base, esperado', [
    ('112223330001', '81'),
    ('114447770001', '61'),
    ('000000010001', '36'),
])
def test_calcular_digitos(base, esperado):
    assert calcular_digitos(base) == esperado


# --- validar ---

@pytest.mark.parametrize('cnpj', [
    '11.222.333/0001-81',
    '11222333000181',
    '11.444.777/0001-61',
])
def test_cnpj_valido(cnpj):
    assert validar(cnpj) is True

@pytest.mark.parametrize('cnpj', [
    '11.222.333/0001-80',   # dígitos verificadores errados
    '11.222.333/0001-18',   # dígitos verificadores invertidos
    '1122233300018',        # 13 dígitos
    '112223330001810',      # 15 dígitos
    '123.456.789-09',       # um CPF válido não é um CNPJ válido
    '',                     # vazio
])
def test_cnpj_invalido(cnpj):
    assert validar(cnpj) is False

@pytest.mark.parametrize('digito', '0123456789')
def test_sequencia_repetida_e_invalida(digito):
    assert validar(digito * 14) is False


# --- formatar ---

def test_formatar_aplica_mascara():
    assert formatar('11222333000181') == '11.222.333/0001-81'

def test_formatar_cnpj_ja_formatado():
    assert formatar('11.222.333/0001-81') == '11.222.333/0001-81'

@pytest.mark.parametrize('cnpj', ['123', '112223330001810', ''])
def test_formatar_tamanho_errado_levanta_erro(cnpj):
    with pytest.raises(ValueError, match='14 dígitos'):
        formatar(cnpj)


# --- gerar ---
# Valor aleatório: testamos propriedades, não o valor exato.

def test_gerar_retorna_cnpj_valido():
    for _ in range(100):
        assert validar(gerar())

def test_gerar_sem_mascara_tem_14_digitos():
    cnpj = gerar()
    assert len(cnpj) == 14 and cnpj.isdigit()

def test_gerar_cria_cnpj_de_matriz():
    assert gerar()[8:12] == '0001'

def test_gerar_formatado_tem_mascara():
    cnpj = gerar(formatado=True)
    assert len(cnpj) == 18
    assert (cnpj[2], cnpj[6], cnpj[10], cnpj[15]) == ('.', '.', '/', '-')

def test_gerar_com_sorteio_controlado(monkeypatch):
    # Fixando o sorteio, dá para conferir o resultado exato: raiz 11222333.
    sorteios = iter([1, 1, 2, 2, 2, 3, 3, 3])
    monkeypatch.setattr('docval.cnpj.random.randint', lambda a, b: next(sorteios))

    assert gerar() == '11222333000181'
