# Grin Interpreter

An interpreter for Grin, a small BASIC-like language: variables, typed arithmetic, string operations and console input.

**Write-up and live demo:** https://steb.inc/projects/grin-interpreter

## About

Grin is a line-oriented language in the spirit of early BASIC. This interpreter reads a program from standard input (ending with a single "."), then executes it statement by statement against a variable table, reading any further input the program asks for.

The lexer and parser were provided as a starting point. The interpreter is split into small modules for statements, arithmetic and jumps, each with its own unit tests.

Status: GOTO to a label, GOSUB, RETURN and END work. GOTO with a numeric target is not yet supported. `IF` conditions compare variables or literals using `=`, `<>`, `<`, `<=`, `>` or `>=`.

## Highlights

- LET, PRINT, INNUM and INSTR for variables and I/O
- ADD, SUB, MULT and DIV across integers, floats and strings
- Strings concatenate with ADD and repeat with MULT; integers and floats mix as in the spec
- Unit tests for each interpreter module (69 tests in the suite)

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
