"""Definição dos tokens reconhecidos pelo analisador léxico da Mini-Python."""

from dataclasses import dataclass
from enum import Enum, auto
from typing import Any


class TokenType(Enum):
    # Palavras reservadas
    IF = auto()
    ELSE = auto()
    WHILE = auto()
    PRINT = auto()
    READ = auto()
    AND = auto()
    OR = auto()
    NOT = auto()
    TRUE = auto()
    FALSE = auto()

    # Elementos léxicos
    IDENTIFIER = auto()
    NUMBER = auto()
    STRING = auto()

    # Operadores
    ASSIGN = auto()
    PLUS = auto()
    MINUS = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    GREATER = auto()
    LESS = auto()
    GREATER_EQUAL = auto()
    LESS_EQUAL = auto()
    EQUAL = auto()
    NOT_EQUAL = auto()

    # Delimitadores
    LEFT_PAREN = auto()
    RIGHT_PAREN = auto()
    COLON = auto()
    COMMA = auto()

    # Estrutura de linhas e indentação
    NEWLINE = auto()
    INDENT = auto()
    DEDENT = auto()
    EOF = auto()


@dataclass(frozen=True)
class Token:
    type: TokenType
    value: Any
    line: int
    column: int

    def __str__(self) -> str:
        return f"{self.type.name}({self.value!r}) - linha {self.line}, coluna {self.column}"
