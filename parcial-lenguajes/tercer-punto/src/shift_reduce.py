# -*- coding: utf-8 -*-
# Parser ascendente basado en pila (shunting-yard) para:
#   E -> E + T | T
#   T -> T * F | F
#   F -> ( E ) | id
#
# Acepta si la expresión es sintácticamente válida (no evalúa),
# maneja precedencia (* > +), asociatividad izquierda y paréntesis.

from typing import List
from .lexer import lex

PREC = {'+': 1, '*': 2}
LEFT_ASSOC = {'+': True, '*': True}

def is_op(tok: str) -> bool:
    return tok in PREC

def parse_bottom_up(s: str) -> bool:
    try:
        tokens = [t[0] for t in lex(s)]
    except Exception:
        return False

    ops: List[str] = []    # pila de operadores/paréntesis
    out_cnt = 0            # contamos "operandos" consumidos (id o cierres válidos)

    # Espera inicial: operando o '('
    expect_operand = True

    for tok in tokens:
        if tok == 'id':
            if not expect_operand:
                return False
            out_cnt += 1
            expect_operand = False  # ahora debe venir operador o ')'
        elif tok == '(':
            if not expect_operand:
                return False
            ops.append(tok)
            expect_operand = True
        elif tok == ')':
            if expect_operand:
                return False  # no puede cerrar justo después de esperar operando
            # vaciar hasta '('
            while ops and ops[-1] != '(':
                op = ops.pop()
                # cada operador combina 2 operandos en 1
                if out_cnt < 2:
                    return False
                out_cnt -= 1
            if not ops or ops[-1] != '(':
                return False  # paréntesis desbalanceados
            ops.pop()  # quita '('
            expect_operand = False
        elif is_op(tok):
            if expect_operand:
                return False  # operador donde se esperaba operando
            # pop mientras haya operador con mayor precedencia o igual (izq-asoc)
            while ops and is_op(ops[-1]):
                top = ops[-1]
                if PREC[top] > PREC[tok] or (PREC[top] == PREC[tok] and LEFT_ASSOC[top]):
                    ops.pop()
                    if out_cnt < 2:
                        return False
                    out_cnt -= 1
                else:
                    break
            ops.append(tok)
            expect_operand = True   # después de operador, esperar operando
        else:
            # token no reconocido por la gramática
            return False

    # al final debemos haber leído un operando
    if expect_operand:
        return False

    # vaciar pila de operadores
    while ops:
        op = ops.pop()
        if op in ('(', ')'):
            return False  # paréntesis sin cerrar
        if out_cnt < 2:
            return False
        out_cnt -= 1

    # expresión bien formada si quedó un solo resultado
    return out_cnt == 1
