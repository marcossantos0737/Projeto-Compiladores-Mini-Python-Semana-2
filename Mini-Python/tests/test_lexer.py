import pytest

from src.lexer import LexerError, tokenize
from src.token import TokenType


def token_types(source):
    return [token.type for token in tokenize(source)]


def test_identificador_atribuicao_e_numero():
    tokens = tokenize("idade = 20")
    assert [t.type for t in tokens] == [
        TokenType.IDENTIFIER, TokenType.ASSIGN,
        TokenType.NUMBER, TokenType.NEWLINE, TokenType.EOF
    ]
    assert tokens[0].value == "idade"
    assert tokens[2].value == "20"


def test_palavras_reservadas():
    tokens = tokenize("if else while print read and or not True False")
    assert [t.type for t in tokens[:-2]] == [
        TokenType.IF, TokenType.ELSE, TokenType.WHILE,
        TokenType.PRINT, TokenType.READ, TokenType.AND,
        TokenType.OR, TokenType.NOT, TokenType.TRUE, TokenType.FALSE
    ]


def test_operadores_de_dois_caracteres():
    tokens = tokenize("a >= b == c != d <= e")
    assert TokenType.GREATER_EQUAL in [t.type for t in tokens]
    assert TokenType.EQUAL in [t.type for t in tokens]
    assert TokenType.NOT_EQUAL in [t.type for t in tokens]
    assert TokenType.LESS_EQUAL in [t.type for t in tokens]


def test_string_com_aspas_simples_e_duplas():
    tokens = tokenize("nome = \"Ana\"\nrecado = 'Oi'")
    strings = [t.value for t in tokens if t.type == TokenType.STRING]
    assert strings == ["Ana", "Oi"]


def test_numero_inteiro_e_decimal():
    tokens = tokenize("a = 12\nb = 3.14")
    numbers = [t.value for t in tokens if t.type == TokenType.NUMBER]
    assert numbers == ["12", "3.14"]


def test_comentario_e_espacos_sao_ignorados():
    tokens = tokenize("  # comentário\nx = 1  # outro comentário")
    assert all(t.value != "#" for t in tokens)
    assert TokenType.IDENTIFIER in [t.type for t in tokens]


def test_indentacao_gera_indent_e_dedent():
    source = "if True:\n    print(1)\nprint(2)"
    types = token_types(source)
    assert TokenType.INDENT in types
    assert TokenType.DEDENT in types


def test_delimitadores():
    tokens = tokenize("print(1, 2):")
    types = [t.type for t in tokens]
    assert TokenType.LEFT_PAREN in types
    assert TokenType.RIGHT_PAREN in types
    assert TokenType.COMMA in types
    assert TokenType.COLON in types


def test_caractere_invalido_gera_erro():
    with pytest.raises(LexerError, match="caractere inválido"):
        tokenize("x = 10 @")


def test_string_nao_fechada_gera_erro():
    with pytest.raises(LexerError, match="string não foi fechada"):
        tokenize('nome = "Ana')


def test_indentacao_inconsistente_gera_erro():
    source = "if True:\n    print(1)\n  print(2)"
    with pytest.raises(LexerError, match="indentação não corresponde"):
        tokenize(source)


def test_tab_na_indentacao_gera_erro():
    with pytest.raises(LexerError, match="tabulações"):
        tokenize("if True:\n\tprint(1)")
