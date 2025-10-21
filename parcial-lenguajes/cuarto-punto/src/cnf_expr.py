# -*- coding: utf-8 -*-
from typing import Dict, List, Set, Tuple

Grammar = Dict[str, List[List[str]]]

def original_etf_cfg() -> Tuple[str, Grammar]:
    # Enunciado original:
    #   E -> E + T | T
    #   T -> T * F | F
    #   F -> ( E ) | id
    G: Grammar = {
        'E': [['E','+','T'], ['T']],
        'T': [['T','*','F'], ['F']],
        'F': [['(','E',')'], ['id']],
        # Preterminales (para CYK):
        'PLUS': [['+']],
        'TIMES': [['*']],
        'LP': [['(']],
        'RP': [[')']],
        'ID': [['id']],
    }
    return 'E', G

def cnf_like_rules(start: str, G: Grammar):
    """
    Reglas efectivas para CYK:
      - term_rules[a]       = {A | A -> a}
      - bin_rules[(B, C)]   = {A | A -> B C}
      - unit_parents[B]     = {A | A -> B}    (cierre de unitarias en cada celda)
    Se usa binarización con preterminales ya definidas.
    """
    term_rules: Dict[str, Set[str]] = {}
    bin_rules: Dict[Tuple[str, str], Set[str]] = {}
    unit_parents: Dict[str, Set[str]] = {}

    def add_unit(A: str, B: str):
        unit_parents.setdefault(B, set()).add(A)

    def add_term(A: str, a: str):
        term_rules.setdefault(a, set()).add(A)

    def add_bin(A: str, B: str, C: str):
        bin_rules.setdefault((B, C), set()).add(A)

    # Unitarias (cadena de E->T->F->ID):
    add_unit('E', 'T')
    add_unit('T', 'F')
    add_unit('F', 'ID')

    # E -> E + T   ≈   E -> E PLUS_T    y    PLUS_T -> PLUS T
    add_bin('E', 'E', 'PLUS_T')
    add_bin('PLUS_T', 'PLUS', 'T')

    # T -> T * F   ≈   T -> T TIMES_F   y    TIMES_F -> TIMES F
    add_bin('T', 'T', 'TIMES_F')
    add_bin('TIMES_F', 'TIMES', 'F')

    # F -> ( E )   ≈   F -> LP E_RP     y    E_RP -> E RP
    add_bin('F', 'LP', 'E_RP')
    add_bin('E_RP', 'E', 'RP')

    # Preterminales directos
    add_term('PLUS', '+')
    add_term('TIMES', '*')
    add_term('LP', '(')
    add_term('RP', ')')
    add_term('ID', 'id')

    return term_rules, bin_rules, unit_parents
