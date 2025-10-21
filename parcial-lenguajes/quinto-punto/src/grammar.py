# -*- coding: utf-8 -*-
from typing import Dict, List, Set, Tuple

EPS = 'ε'
Grammar = Dict[str, List[List[str]]]

def ll1_expr() -> Tuple[str, Grammar, List[str]]:
    """
    Gramática LL(1) (transformada) del enunciado:
      E  → T E'
      E' → + T E' | ε
      T  → F T'
      T' → * F T' | ε
      F  → ( E ) | id
    """
    G: Grammar = {
        'E':  [['T',"E'"]],
        "E'": [['+','T',"E'"], [EPS]],
        'T':  [['F',"T'"]],
        "T'": [['*','F',"T'"], [EPS]],
        'F':  [['(','E',')'], ['id']],
    }
    start = 'E'
    terminals = ['id','+','*','(',')','$']
    return start, G, terminals

def first_sets(G: Grammar) -> Dict[str, Set[str]]:
    first: Dict[str, Set[str]] = {A:set() for A in G}
    changed = True
    while changed:
        changed = False
        for A, alts in G.items():
            for rhs in alts:
                nullable = True
                for X in rhs:
                    if X in G:
                        add = first[X] - {EPS}
                        if not add.issubset(first[A]):
                            first[A] |= add; changed = True
                        if EPS not in first[X]:
                            nullable = False; break
                    else:
                        if X not in first[A]:
                            first[A].add(X); changed = True
                        nullable = False; break
                if nullable and EPS not in first[A]:
                    first[A].add(EPS); changed = True
    return first

def follow_sets(G: Grammar, start: str, first: Dict[str, Set[str]]) -> Dict[str, Set[str]]:
    follow: Dict[str, Set[str]] = {A:set() for A in G}
    follow[start].add('$')
    changed = True
    while changed:
        changed = False
        for A, alts in G.items():
            for rhs in alts:
                for i, X in enumerate(rhs):
                    if X in G:
                        beta = rhs[i+1:]
                        if beta:
                            nullable = True
                            acc: Set[str] = set()
                            for Y in beta:
                                if Y in G:
                                    acc |= (first[Y] - {EPS})
                                    if EPS not in first[Y]:
                                        nullable = False; break
                                else:
                                    acc.add(Y); nullable = False; break
                            if not acc.issubset(follow[X]):
                                follow[X] |= acc; changed = True
                            if nullable and not follow[A].issubset(follow[X]):
                                follow[X] |= follow[A]; changed = True
                        else:
                            if not follow[A].issubset(follow[X]):
                                follow[X] |= follow[A]; changed = True
    return follow

def predict_sets(G: Grammar, start: str) -> Dict[Tuple[str, Tuple[str,...]], Set[str]]:
    """PREDICT(A→α) = FIRST(α) \ {ε}  ∪  (FOLLOW(A) si ε∈FIRST(α))."""
    first = first_sets(G)
    follow = follow_sets(G, start, first)
    pred: Dict[Tuple[str, Tuple[str,...]], Set[str]] = {}
    for A, alts in G.items():
        for rhs in alts:
            terms: Set[str] = set()
            nullable = True
            for X in rhs:
                if X in G:
                    terms |= (first[X] - {EPS})
                    if EPS not in first[X]:
                        nullable = False; break
                else:
                    terms.add(X); nullable = False; break
            if nullable:
                terms |= follow[A]
            pred[(A, tuple(rhs))] = terms
    return pred
