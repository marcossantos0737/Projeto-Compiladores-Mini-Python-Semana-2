# Mini-Python — Analisador Léxico

Projeto acadêmico da parte de Compiladores: desenvolvimento de um compilador para uma linguagem simplificada baseada em Python.

## Entrega 2 — Analisador Léxico (Scanner)

O analisador léxico lê o código-fonte da Mini-Python e o transforma em uma sequência de tokens. Cada token contém seu tipo, valor, linha e coluna de origem.

### Funcionalidades implementadas

- Reconhecimento de palavras reservadas: `if`, `else`, `while`, `print`, `read`, `and`, `or`, `not`, `True` e `False`.
- Reconhecimento de identificadores, números inteiros e decimais e strings.
- Reconhecimento de operadores aritméticos, relacionais e de atribuição.
- Reconhecimento de parênteses, dois-pontos e vírgulas.
- Geração de `NEWLINE`, `INDENT`, `DEDENT` e `EOF`.
- Ignora espaços em branco e comentários iniciados por `#`.
- Informa erros léxicos com linha e coluna.

### Estrutura do projeto

```text
Mini-Python/
│
├── docs/
│   └── Projeto Compiladores.pdf
│
├── examples/
│   └── exemplo.pymini
│
├── src/
│   ├── __init__.py
│   ├── lexer.py
│   └── token.py
│
├── tests/
│   └── test_lexer.py
│
├── README.md
│
└── requirements.txt
```

### Como executar

Recomendado: Python 3.10 ou superior.

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Execute os testes:

```bash
python -m pytest -v
```

3. Teste o Scanner manualmente:

```bash
python -c "from src.lexer import tokenize; print('\\n'.join(map(str, tokenize('idade = 20\\nprint(idade)'))))"
```

### Exemplo

Código-fonte:

```python
idade = 20
print(idade)
```

Tokens gerados, de forma simplificada:

```text
IDENTIFIER('idade')
ASSIGN('=')
NUMBER('20')
NEWLINE
PRINT('print')
LEFT_PAREN('(')
IDENTIFIER('idade')
RIGHT_PAREN(')')
NEWLINE
EOF
```

### Observações

- O Scanner não executa o programa; ele apenas reconhece e classifica os elementos.
- A análise sintática e a análise semântica serão desenvolvidas nas próximas etapas.
- A indentação utiliza espaços. Tabulações na indentação são rejeitadas para evitar ambiguidades.
- A conversão do valor recebido por `read()` e a verificação de tipos pertencem a etapas posteriores do compilador.
