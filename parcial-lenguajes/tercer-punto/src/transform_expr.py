# -*- coding: utf-8 -*-

from typing import Dict, List, Tuple

EPS = 'ε'
Grammar = Dict[str, List[List[str]]]

def original_expr() -> Tuple[str, Grammar]:
    G: Grammar = {
        'E': [['E', '+', 'T'], ['T']],
        'T': [['T', '*', 'F'], ['F']],
        'F': [['(', 'E', ')'], ['id']],
    }
    return 'E', G

def transform_to_ll1(start: str, G: Grammar) -> Tuple[str, Grammar]:
    # Validación básica del patrón esperado
    def prod(A): return G.get(A, [])
    if (prod('E') != [['E','+','T'], ['T']] or
        prod('T') != [['T','*','F'], ['F']] or
        prod('F') != [['(','E',')'], ['id']]):
        raise ValueError("La gramática no coincide con el patrón clásico E/T/F del enunciado.")

    Gll1: Grammar = {
        'E'  : [['T', "E'"]],
        "E'" : [['+', 'T', "E'"], [EPS]],
        'T'  : [['F', "T'"]],
        "T'" : [['*', 'F', "T'"], [EPS]],
        'F'  : [['(', 'E', ')'], ['id']],
    }
    return start, Gll1

def pretty(G: Grammar) -> str:
    rows = []
    for A, alts in G.items():
        rhs = [' '.join(alt) for alt in alts]
        rows.append(f"{A} -> " + " | ".join(rhs))
    return "\n".join(rows)
