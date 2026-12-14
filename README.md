# docval

Validador de CPF via linha de comando.

## Uso

```bash
# Validar um ou mais CPFs (com ou sem máscara)
docval validar 123.456.789-09 52998224725

# Gerar CPFs válidos para testes
docval gerar
docval gerar -n 5 --formatado
```

O comando `validar` retorna código de saída `0` se todos os CPFs forem válidos e `1` se algum for inválido.

## Desenvolvimento

```bash
uv sync
uv run pytest
uv run docval validar 123.456.789-09
```
