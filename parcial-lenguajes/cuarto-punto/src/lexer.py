# -*- coding: utf-8 -*-
import re
from typing import List, Tuple

Token = Tuple[str, str]  # (type, lexeme)

RE_ID  = re.compile(r'[A-Za-z_][A-Za-z0-9_]*')
RE_NUM = re.compile(r'\d+')

LITS = {'+':'+', '*':'*', '(':'(', ')':')'}

def lex(s: str) -> List[Token]:
    """Lex sencillo: devuelve tipos: 'id', '+', '*', '(', ')'."""
    s = s.strip()
    out: List[Token] = []
    i = 0
    while i < len(s):
        c = s[i]
        if c.isspace():
            i += 1
            continue
        if c in LITS:
            out.append((c, c)); i += 1; continue
        m = RE_NUM.match(s, i)
        if m:
            out.append(("id", m.group())); i = m.end(); continue
        m = RE_ID.match(s, i)
        if m:
            out.append(("id", m.group())); i = m.end(); continue
        raise ValueError(f"Carácter inesperado en {i}: {s[i:]}")
    return out
