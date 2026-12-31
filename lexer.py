from dataclasses import dataclass

KEYWORDS = {"int", "if", "else", "while", "for", "print", "return"}

TWO_CHAR_TOKEN_MAP = {
    "<=": "LE",
    ">=": "GE",
    "==": "EQ",
    "!=": "NE",
    "<<": "LSHIFT",
}

SINGLE_CHAR_TOKEN_MAP = {
    "+": "PLUS",
    "-": "MINUS",
    "*": "STAR",
    "=": "ASSIGN",
    "<": "LT",
    ">": "GT",
    "?": "QUESTION",
    ":": "COLON",
    ";": "SEMI",
    ",": "COMMA",
    "(": "LPAREN",
    ")": "RPAREN",
    "{": "LBRACE",
    "}": "RBRACE",
    "[": "LBRACKET",
    "]": "RBRACKET",
}


class LexerError(SyntaxError):
    """Raised when an invalid character or token is encountered."""


@dataclass
class Token:
    kind: str
    value: str
    line: int


class Lexer:
    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.line = 1
        self.length = len(source)

    def _peek(self, offset: int = 0) -> str:
        idx = self.pos + offset
        return self.source[idx] if idx < self.length else ""

    def _advance(self) -> str:
        ch = self.source[self.pos]
        self.pos += 1
        if ch == "\n":
            self.line += 1
        return ch

    def tokenize(self) -> list[Token]:
        tokens: list[Token] = []

        while self.pos < self.length:
            ch = self._peek()

            # Whitespace
            if ch in " \t\r\n":
                self._advance()
                continue

            # Single-line comments (// ...)
            if ch == "/" and self._peek(1) == "/":
                while self.pos < self.length and self._peek() != "\n":
                    self._advance()
                continue

            # Block comments (/* ... */) for safety if teammates use them
            if ch == "/" and self._peek(1) == "*":
                start_line = self.line
                self._advance()
                self._advance()
                closed = False
                while self.pos < self.length:
                    if self._peek() == "*" and self._peek(1) == "/":
                        self._advance()
                        self._advance()
                        closed = True
                        break
                    self._advance()
                if not closed:
                    raise LexerError(f"Line {start_line}: Unterminated block comment")
                continue

            # Integer literals
            if ch.isdigit():
                start_line = self.line
                digits: list[str] = []
                while self._peek().isdigit():
                    digits.append(self._advance())
                num_str = "".join(digits)
                tokens.append(Token("NUMBER", num_str, start_line))
                continue

            # Identifiers and keywords
            if ch.isalpha() or ch == "_":
                start_line = self.line
                chars: list[str] = []
                while self._peek().isalnum() or self._peek() == "_":
                    chars.append(self._advance())
                ident = "".join(chars)
                kind = ident.upper() if ident in KEYWORDS else "IDENT"
                tokens.append(Token(kind, ident, start_line))
                continue

            # Two-character operators (<=, >=, ==, !=)
            two = ch + self._peek(1)
            if two in TWO_CHAR_TOKEN_MAP:
                start_line = self.line
                self._advance()
                self._advance()
                tokens.append(Token(TWO_CHAR_TOKEN_MAP[two], two, start_line))
                continue

            # Single-character tokens
            if ch in SINGLE_CHAR_TOKEN_MAP:
                start_line = self.line
                self._advance()
                tokens.append(Token(SINGLE_CHAR_TOKEN_MAP[ch], ch, start_line))
                continue

            raise LexerError(f"Line {self.line}: Unexpected character '{ch}'")

        tokens.append(Token("EOF", "", self.line))
        return tokens


def format_tokens(tokens: list[Token]) -> str:
    return "\n".join(f"{t.line:3d}: {t.kind:10s} {t.value!r}" for t in tokens)