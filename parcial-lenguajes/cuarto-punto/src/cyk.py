# -*- coding: utf-8 -*-
from typing import List, Set
from .lexer import lex
from .cnf_expr import original_etf_cfg, cnf_like_rules

def _unit_closure(cell: Set[str], unit_parents) -> None:
    """Cierra A =>* B vía unitarias, dentro de la celda CYK."""
    changed = True
    while changed:
        changed = False
        to_add = set()
        for B in list(cell):
            for A in unit_parents.get(B, ()):
                if A not in cell:
                    to_add.add(A)
        if to_add:
            cell |= to_add
            changed = True

def cyk_accept(s: str) -> bool:
    start, G = original_etf_cfg()
    term_rules, bin_rules, unit_parents = cnf_like_rules(start, G)

    toks = [t[0] for t in lex(s)]
    n = len(toks)
    if n == 0:
        return False

    P: List[List[Set[str]]] = [[set() for _ in range(n)] for _ in range(n)]

    # Base: longitud 1
    for i, a in enumerate(toks):
        cell = P[i][i]
        for A in term_rules.get(a, ()):
            cell.add(A)
        _unit_closure(cell, unit_parents)

    # Longitudes >= 2
    for span in range(2, n+1):
        for i in range(0, n-span+1):
            j = i + span - 1
            cell = P[i][j]
            for k in range(i, j):
                lefts = P[i][k]
                rights = P[k+1][j]
                if not lefts or not rights:
                    continue
                for B in lefts:
                    for C in rights:
                        for A in bin_rules.get((B, C), ()):
                            cell.add(A)
            if cell:
                _unit_closure(cell, unit_parents)

    return start in P[0][n-1]
