# Grin Interpreter

An interpreter for Grin, a small BASIC-like language: variables, arithmetic, input, labels, conditional jumps and subroutines.

**Write-up and live demo:** https://steb.inc/projects/grin-interpreter

## About

Grin is a line-oriented language in the spirit of early BASIC. This interpreter reads a program from standard input (ending with a single "."), resolves its labels, and executes it statement by statement with a program counter, a variable table and a return stack.

The lexer and parser were provided as a starting point. The interpreter itself is split into small modules for statements, arithmetic and jumps, each covered by its own unit tests.

## Highlights

- LET, PRINT, INNUM and INSTR for variables and I/O
- ADD, SUB, MULT and DIV across integers, floats and strings
- GOTO and GOSUB/RETURN with labels or relative line offsets, optionally conditional (IF x < y)
- Unit tests for each interpreter module (63 tests in the suite)

## Tech

Python · Lexing & parsing · unittest

## Run it

```bash
python project3.py < program.grin
python -m unittest discover -s tests/grin -t tests/grin
```

## Credits

Author: Youssef Dessouky.

Provided by the course as starter code: `grin/lexing.py`, `grin/location.py`, `grin/parsing.py`, `grin/token.py`, `grin/__init__.py`, `prepare_submission.py`, `project3_sanitycheck.py`, `tests/grin/test_lexing.py`, `tests/grin/test_location.py`, `tests/grin/test_parsing.py`, `tests/grin/test_token.py`.

---

Built at UC Irvine (2024).
