# -*- coding: utf-8 -*-
from typing import Dict, List, Tuple, Set
from .grammar import predict_sets, ll1_expr, Grammar, EPS
from .lexer import lex

class MatchError(Exception): pass

class RDMatcher:
    """
    Descendente recursivo LL(1) *genérico*:
    - Usa PREDICT(A→α) para decidir qué alternativa tomar según lookahead.
    - Si ninguna alternativa aplica, error de emparejamiento.
    """
    def __init__(self, s: str, start: str, G: Grammar,
                 predict: Dict[Tuple[str, Tuple[str,...]], Set[str]]):
        self.tokens: List[str] = [t[0] for t in lex(s)]
        self.i = 0
        self.start = start
        self.G = G
        self.predict = predict

    def la(self) -> str:
        return self.tokens[self.i]

    def match(self, a: str) -> None:
        if self.la() == a:
            self.i += 1
        else:
            raise MatchError(f"Se esperaba {a} y llegó {self.la()}")

    def parse(self) -> bool:
        ok = self._A(self.start)
        if ok and self.la() == '$':
            return True
        return False

    def _A(self, A: str) -> bool:
        a = self.la()
        # Busca la producción cuya PREDICT contenga a
        for rhs in self.G[A]:
            if a in self.predict[(A, tuple(rhs))]:
                return self._expand(rhs)
        # Si no matchea ninguna, error
        want = [list(rhs) for rhs in self.G[A]]
        raise MatchError(f"No hay producción válida para {A} con lookahead {a}. Alternativas: {want}")

    def _expand(self, rhs: List[str]) -> bool:
        for X in rhs:
            if X == EPS:
                return True
            if X in self.G:      # no terminal
                if not self._A(X): return False
            else:                 # terminal
                self.match(X)
        return True

def parse_by_predict(s: str) -> bool:
    start, G, _ = ll1_expr()
    pred = predict_sets(G, start)
    try:
        p = RDMatcher(s, start, G, pred)
        return p.parse()
    except MatchError:
        return False
