import re
import sys

# A very simple lexer for demonstration purposes
# It ignores comments, splits lexemes, and builds a table lexeme->token

# Define token patterns
TOKEN_SPECIFICATION = [
    ('NUMBER',   r"\d+(?:\.\d*)?"),   # Integer or decimal number
    ('ID',       r"[A-Za-z_]\w*"),      # Identifiers
    ('OP',       r"[+\-*/=<>!]+"),      # Operators
    ('PUNCT',    r"[(){}\[\],;.]"),    # Punctuation
    ('STRING',   r'".*?"'),             # String literal
    ('SKIP',     r"[ \t]+"),           # Skip over spaces and tabs
    ('NEWLINE',  r"\n"),               # Line endings
    ('MISMATCH', r".")                  # Any other character
]

# Compile into regex
TOK_REGEX = '|'.join('(?P<%s>%s)' % pair for pair in TOKEN_SPECIFICATION)

# comment regex: single-line // or multiline /* */
COMMENT_RE = re.compile(r"//.*?$|/\*.*?\*/", re.DOTALL | re.MULTILINE)

KEYWORDS = {'if', 'else', 'while', 'for', 'return', 'int', 'float', 'char', 'void'}


def lex(text):
    """Generator that yields (lexeme, token) pairs from the input text."""
    # remove comments first
    text = COMMENT_RE.sub('', text)
    line_num = 1
    line_start = 0
    for mo in re.finditer(TOK_REGEX, text):
        kind = mo.lastgroup
        value = mo.group()
        if kind == 'NUMBER':
            token = 'NUMBER'
        elif kind == 'ID':
            token = 'KEYWORD' if value in KEYWORDS else 'IDENTIFIER'
        elif kind == 'OP':
            token = 'OPERATOR'
        elif kind == 'PUNCT':
            token = 'PUNCTUATION'
        elif kind == 'STRING':
            token = 'STRING'
        elif kind == 'SKIP' or kind == 'NEWLINE':
            if kind == 'NEWLINE':
                line_num += 1
                line_start = mo.end()
            continue
        elif kind == 'MISMATCH':
            token = 'UNKNOWN'
        yield value, token


def main():
    if len(sys.argv) < 2:
        print('Usage: python lexical_analyzer.py <source-file>')
        sys.exit(1)
    filename = sys.argv[1]
    with open(filename, 'r', encoding='utf-8') as f:
        data = f.read()
    table = []
    for lexeme, token in lex(data):
        table.append((lexeme, token))
    # Print table
    print(f"{'Lexeme':<20}Token")
    print('-' * 30)
    for lexeme, token in table:
        print(f"{lexeme:<20}{token}")


if __name__ == '__main__':
    main()
