# -*- coding: utf-8 -*-
import random

OPS = ['+', '*']

def make_expr(size: int, seed: int = None) -> str:
    """
    Genera SIEMPRE una expresión VÁLIDA.
    Interpretamos 'size' como 'complejidad': ~n_operadores = max(0, size//2).
    La longitud en tokens será ~2*n_operadores+1 (sin contar paréntesis opcionales).
    """
    rnd = random.Random(seed)
    n_ops = max(0, size // 2)

    # base
    expr = "id"
    for k in range(n_ops):
        op = rnd.choice(OPS)
        # a veces parentizamos el lado derecho
        right = "id"
        if rnd.random() < 0.35:
            right = f"(id)"
        expr = f"{expr}{op}{right}"

    # a veces parentizamos todo
    if rnd.random() < 0.25 and n_ops > 0:
        expr = f"({expr})"
    return expr
