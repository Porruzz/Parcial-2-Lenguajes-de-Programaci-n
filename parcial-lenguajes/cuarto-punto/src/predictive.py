# -*- coding: utf-8 -*-
# Parser predictivo LL(1) por descenso recursivo
# Gramática (transformada):
#   E  → T E'
#   E' → + T E' | ε
#   T  → F T'
#   T' → * F T' | ε
#   F  → ( E ) | id

from typing import List, Tuple
from .lexer import lex

Token = Tuple[str, str]

class RDParser:
    def __init__(self, s: str):
        # tokens: usamos solo el tipo ('id','+','*','(',')'), + '$' final
        self.tokens: List[str] = [t[0] for t in lex(s)] + ['$']
        self.i = 0

    def la(self) -> str:
        return self.tokens[self.i]

    def match(self, a: str) -> bool:
        if self.la() == a:
            self.i += 1
            return True
        return False

    # E -> T E'
    def E(self) -> bool:
        return self.T() and self.Ep()

    # E' -> + T E' | ε
    def Ep(self) -> bool:
        if self.la() == '+':
            return self.match('+') and self.T() and self.Ep()
        # ε
        return True

    # T -> F T'
    def T(self) -> bool:
        return self.F() and self.Tp()

    # T' -> * F T' | ε
    def Tp(self) -> bool:
        if self.la() == '*':
            return self.match('*') and self.F() and self.Tp()
        # ε
        return True

    # F -> ( E ) | id
    def F(self) -> bool:
        if self.la() == 'id':
            return self.match('id')
        if self.la() == '(':
            return self.match('(') and self.E() and self.match(')')
        return False

def predictive_accept(s: str) -> bool:
    p = RDParser(s)
    ok = p.E() and p.la() == '$'
    return ok
