# -*- coding: utf-8 -*-
from typing import Dict, List, Set, Tuple

EPS = 'ε'

Grammar = Dict[str, List[List[str]]]

# Gramática LL(1) fija (transformada)
def arith_ll1() -> Tuple[str, Grammar]:
    G: Grammar = {
        'E':  [['T','E\'']],
        'E\'': [['+','T','E\''], [EPS]],
        'T':  [['F','T\'']],
        'T\'': [['*','F','T\''], [EPS]],
        'F':  [['(','E',')'], ['id']]
    }
    return 'E', G

def FIRST(G: Grammar) -> Dict[str, Set[str]]:
    first: Dict[str, Set[str]] = {A:set() for A in G}
    changed = True
    while changed:
        changed = False
        for A, alts in G.items():
            for rhs in alts:
                if len(rhs)==1 and rhs[0] not in G:
                    if rhs[0] not in first[A]:
                        first[A].add(rhs[0]); changed=True
                    continue
                nullable_prefix = True
                for X in rhs:
                    if X in G:
                        add = first[X] - {EPS}
                        if not add.issubset(first[A]):
                            first[A] |= add; changed=True
                        if EPS not in first[X]:
                            nullable_prefix = False; break
                    else:  # terminal
                        if X not in first[A]:
                            first[A].add(X); changed=True
                        nullable_prefix = False; break
                if nullable_prefix:
                    if EPS not in first[A]:
                        first[A].add(EPS); changed=True
    return first

def FOLLOW(start: str, G: Grammar, first: Dict[str, Set[str]]) -> Dict[str, Set[str]]:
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
                            # FIRST(beta) \ {ε}
                            acc: Set[str] = set()
                            nullable = True
                            for Y in beta:
                                if Y in G:
                                    acc |= (first[Y]-{EPS})
                                    if EPS not in first[Y]:
                                        nullable=False; break
                                else:
                                    acc.add(Y); nullable=False; break
                            if not acc.issubset(follow[X]):
                                follow[X] |= acc; changed=True
                            if nullable:
                                if not follow[A].issubset(follow[X]):
                                    follow[X] |= follow[A]; changed=True
                        else:
                            if not follow[A].issubset(follow[X]):
                                follow[X] |= follow[A]; changed=True
    return follow

def PREDICT(G: Grammar, first: Dict[str, Set[str]], follow: Dict[str, Set[str]]):
    preds = {}  # (A, tuple(rhs)) -> set(term)
    for A, alts in G.items():
        for rhs in alts:
            k = (A, tuple(rhs))
            s = set()
            nullable = True
            for X in rhs:
                if X in G:
                    s |= (first[X]-{EPS})
                    if EPS not in first[X]:
                        nullable=False; break
                else:
                    s.add(X); nullable=False; break
            if nullable:
                s |= follow[A]
            preds[k] = s
    return preds

def ll1_table(start: str, G: Grammar) -> Dict[Tuple[str,str], List[str]]:
    f = FIRST(G)
    fo = FOLLOW(start, G, f)
    preds = PREDICT(G, f, fo)
    table: Dict[Tuple[str,str], List[str]] = {}
    for (A, rhs), terms in preds.items():
        for a in terms:
            key = (A, a)
            if key in table:
                table[key].append(' '.join(rhs))
            else:
                table[key] = [' '.join(rhs)]
    return f, fo, preds, table
