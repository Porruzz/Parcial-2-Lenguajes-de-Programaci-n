    # -*- coding: utf-8 -*-
import argparse
from .grammar import ll1_expr, first_sets, follow_sets, predict_sets
from .matcher import parse_by_predict
from .lexer import lex

def main():
    ap = argparse.ArgumentParser(description="Punto 5: Emparejamiento por PREDICT (descendente recursivo)")
    ap.add_argument("--show", action="store_true", help="Imprime gramática y conjuntos FIRST/FOLLOW")
    ap.add_argument("--predict", action="store_true", help="Imprime conjuntos de PREDICCIÓN(A→α)")
    ap.add_argument("--parse", help='Analiza una cadena, e.g. "id+id*id"')
    args = ap.parse_args()

    start, G, _ = ll1_expr()

    if args.show:
        print("== Gramática ==")
        for A, alts in G.items():
            rhs = [" ".join(p) for p in alts]
            print(f"{A} -> {' | '.join(rhs)}")
        f = first_sets(G)
        fo = follow_sets(G, start, f)
        print("\n== FIRST ==");  [print(A, ":", sorted(f[A])) for A in G]
        print("\n== FOLLOW =="); [print(A, ":", sorted(fo[A])) for A in G]

    if args.predict:
        print("== PREDICT ==")
        pred = predict_sets(G, start)
        for (A, rhs), terms in pred.items():
            print(f"{A} -> {' '.join(rhs)} : {sorted(terms)}")

    if args.parse:
        ok = parse_by_predict(args.parse)
        print("ACCEPT" if ok else "REJECT")

if __name__ == "__main__":
    main()
