# docval

Validador e gerador de CPF e CNPJ via linha de comando.

## Uso

```bash
# Validar CPFs e CNPJs (com ou sem máscara; o tipo é detectado pela quantidade de dígitos)
docval validar 123.456.789-09 11.222.333/0001-81

# Gerar documentos válidos para testes
docval gerar                       # 1 CPF
docval gerar -n 5 --formatado      # 5 CPFs com máscara
docval gerar --tipo cnpj -n 3      # 3 CNPJs
```

O comando `validar` retorna código de saída `0` se todos os documentos forem válidos e `1` se algum for inválido.

## Desenvolvimento

```bash
uv sync
uv run pytest
uv run docval validar 123.456.789-09
```
