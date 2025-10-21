# -*- coding: utf-8 -*-
import argparse
from .ll1_sets import ll1_table
from .shift_reduce import parse_bottom_up
from .transform_expr import original_expr, transform_to_ll1, pretty

def main():
    ap = argparse.ArgumentParser(
        description="Punto 3: transformación a LL(1) + FIRST/FOLLOW/PREDICT + ascendente (pila)"
    )
    ap.add_argument("--show-transform", dest="show_transform", action="store_true",
                    help="Muestra la gramática original y su versión LL(1) generada por el programa")
    ap.add_argument("--sets", action="store_true", help="Imprime FIRST y FOLLOW (sobre la LL(1) transformada)")
    ap.add_argument("--predict", action="store_true", help="Imprime PREDICT por producción (LL(1) transformada)")
    ap.add_argument("--ll1", action="store_true", help="Imprime tabla LL(1) y conflictos si los hay (transformada)")
    ap.add_argument("--bottom-up", dest="bottom_up", help="Parsea una entrada con parser ascendente (shunting-yard)")
    ap.add_argument("--file", help="Parsea todas las líneas de un archivo (ascendente)")
    args = ap.parse_args()

    # 1️⃣ Cargar ORIGINAL (del enunciado) y TRANSFORMAR a LL(1)
    start0, G0 = original_expr()
    start, G = transform_to_ll1(start0, G0)

    # 2️⃣ Mostrar transformación
    if args.show_transform:
        print("== Gramática original ==")
        print(pretty(G0))
        print("\n== Gramática LL(1) (transformada) ==")
        print(pretty(G))
        print()

    # 3️⃣ Conjuntos y tabla LL(1)
    f, fo, preds, table = ll1_table(start, G)

    if args.sets:
        print("== FIRST ==")
        for A in G:
            print(A, ":", sorted(f[A]))
        print("\n== FOLLOW ==")
        for A in G:
            print(A, ":", sorted(fo[A]))

    if args.predict:
        print("== PREDICT ==")
        for (A, rhs), terms in preds.items():
            print(f"{A} -> {' '.join(rhs)} : {sorted(terms)}")

    if args.ll1:
        print("== Tabla LL(1) ==")
        conflicts = 0
        for (A, a), prods in sorted(table.items()):
            if len(prods) > 1:
                conflicts += 1
            print(f"[{A},{a}] -> {' / '.join(prods)}")
        print("\n✓ Sin conflictos LL(1)" if conflicts == 0 else f"✗ Conflictos: {conflicts}")

    # 4️⃣ Parser ascendente
    if args.bottom_up:
        ok = parse_bottom_up(args.bottom_up)
        print("ACCEPT" if ok else "REJECT")

    if args.file:
        with open(args.file, "r", encoding="utf-8") as f2:
            for line in f2:
                s = line.strip()
                if not s:
                    continue
                ok = parse_bottom_up(s)
                print(f"{s} -> {'ACCEPT' if ok else 'REJECT'}")

if __name__ == "__main__":
    main()
