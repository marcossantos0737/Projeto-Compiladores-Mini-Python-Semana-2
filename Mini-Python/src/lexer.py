"""Analisador léxico da Mini-Python.

Converte o código-fonte em uma sequência de tokens. A indentação é
significativa: blocos geram INDENT e DEDENT.
"""

from src.token import Token, TokenType


class LexerError(Exception):
    """Erro encontrado durante a análise léxica."""


KEYWORDS = {
    "if": TokenType.IF,
    "else": TokenType.ELSE,
    "while": TokenType.WHILE,
    "print": TokenType.PRINT,
    "read": TokenType.READ,
    "and": TokenType.AND,
    "or": TokenType.OR,
    "not": TokenType.NOT,
    "True": TokenType.TRUE,
    "False": TokenType.FALSE,
}


class Lexer:
    def __init__(self, source: str):
        self.source = source
        self.tokens = []
        self.indent_stack = [0]
        self.line = 1

    def tokenize(self):
        """Analisa todo o texto e retorna a lista de tokens."""
        lines = self.source.splitlines()

        for line_number, raw_line in enumerate(lines, start=1):
            self.line = line_number
            self._process_line(raw_line)

        # Fecha blocos que ainda estejam abertos.
        while len(self.indent_stack) > 1:
            self.indent_stack.pop()
            self._add(TokenType.DEDENT, None, self.line + 1, 1)

        self._add(TokenType.EOF, None, max(1, len(lines) + 1), 1)
        return self.tokens

    def _process_line(self, raw_line: str):
        # Linhas vazias ou contendo apenas comentário não alteram a indentação.
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            return

        # A Mini-Python utiliza espaços para indentação; tabs são rejeitados
        # para evitar níveis ambíguos.
        if "\t" in raw_line[:len(raw_line) - len(raw_line.lstrip())]:
            raise LexerError(
                f"Erro léxico na linha {self.line}, coluna 1: "
                "use espaços em vez de tabulações na indentação."
            )

        indentation = len(raw_line) - len(raw_line.lstrip(" "))
        content = raw_line[indentation:]

        if content.startswith("#"):
            return

        current = self.indent_stack[-1]
        if indentation > current:
            self.indent_stack.append(indentation)
            self._add(TokenType.INDENT, indentation, self.line, 1)
        elif indentation < current:
            while len(self.indent_stack) > 1 and indentation < self.indent_stack[-1]:
                self.indent_stack.pop()
                self._add(TokenType.DEDENT, indentation, self.line, 1)
            if indentation != self.indent_stack[-1]:
                raise LexerError(
                    f"Erro léxico na linha {self.line}, coluna 1: "
                    "indentação não corresponde a um nível anterior."
                )

        self._scan_content(content, indentation)

        # Uma linha lógica com código termina em NEWLINE.
        self._add(TokenType.NEWLINE, "\\n", self.line, len(raw_line) + 1)

    def _scan_content(self, text: str, indentation: int):
        i = 0
        while i < len(text):
            char = text[i]
            column = indentation + i + 1

            if char in " \r":
                i += 1
                continue

            if char == "#":
                break

            if char.isalpha() or char == "_":
                start = i
                i += 1
                while i < len(text) and (text[i].isalnum() or text[i] == "_"):
                    i += 1
                value = text[start:i]
                token_type = KEYWORDS.get(value, TokenType.IDENTIFIER)
                self._add(token_type, value, self.line, column)
                continue

            if char.isdigit():
                start = i
                while i < len(text) and text[i].isdigit():
                    i += 1
                if i < len(text) and text[i] == ".":
                    if i + 1 >= len(text) or not text[i + 1].isdigit():
                        raise LexerError(
                            f"Erro léxico na linha {self.line}, coluna {column}: "
                            "número decimal precisa ter dígitos após o ponto."
                        )
                    i += 1
                    while i < len(text) and text[i].isdigit():
                        i += 1
                value = text[start:i]
                self._add(TokenType.NUMBER, value, self.line, column)
                continue

            if char in ('"', "'"):
                quote = char
                start_column = column
                i += 1
                chars = []
                while i < len(text) and text[i] != quote:
                    if text[i] == "\\" and i + 1 < len(text):
                        escape = text[i + 1]
                        translations = {"n": "\n", "t": "\t", "\\": "\\", '"': '"', "'": "'"}
                        chars.append(translations.get(escape, escape))
                        i += 2
                    else:
                        chars.append(text[i])
                        i += 1
                if i >= len(text):
                    raise LexerError(
                        f"Erro léxico na linha {self.line}, coluna {start_column}: "
                        "string não foi fechada."
                    )
                i += 1
                self._add(TokenType.STRING, "".join(chars), self.line, start_column)
                continue

            two_char = text[i:i + 2]
            two_char_tokens = {
                ">=": TokenType.GREATER_EQUAL,
                "<=": TokenType.LESS_EQUAL,
                "==": TokenType.EQUAL,
                "!=": TokenType.NOT_EQUAL,
            }
            if two_char in two_char_tokens:
                self._add(two_char_tokens[two_char], two_char, self.line, column)
                i += 2
                continue

            single_char_tokens = {
                "=": TokenType.ASSIGN,
                "+": TokenType.PLUS,
                "-": TokenType.MINUS,
                "*": TokenType.MULTIPLY,
                "/": TokenType.DIVIDE,
                ">": TokenType.GREATER,
                "<": TokenType.LESS,
                "(": TokenType.LEFT_PAREN,
                ")": TokenType.RIGHT_PAREN,
                ":": TokenType.COLON,
                ",": TokenType.COMMA,
            }
            if char in single_char_tokens:
                self._add(single_char_tokens[char], char, self.line, column)
                i += 1
                continue

            raise LexerError(
                f"Erro léxico na linha {self.line}, coluna {column}: "
                f"caractere inválido {char!r}."
            )

    def _add(self, token_type, value, line, column):
        self.tokens.append(Token(token_type, value, line, column))


def tokenize(source: str):
    """Atalho para tokenizar uma string de código-fonte."""
    return Lexer(source).tokenize()
