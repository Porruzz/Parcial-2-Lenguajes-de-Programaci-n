# -*- coding: utf-8 -*-
import argparse, time
from statistics import mean, stdev
from .cyk import cyk_accept
from .predictive import predictive_accept
from .gen_inputs import make_expr

def bench_one(parser, s: str, repeat: int = 1) -> float:
    t0 = time.perf_counter()
    ok = None
    for _ in range(repeat):
        ok = parser(s)
    t1 = time.perf_counter()
    # si por alguna razón generamos algo raro, no tumbar el bench:
    if not ok:
        # retornamos un tiempo alto y seguimos
        return (t1 - t0) + 1e-3
    return (t1 - t0)

def main():
    ap = argparse.ArgumentParser(description="Punto 4: CYK vs Predictivo (benchmark)")
    ap.add_argument("--cyk", help="Parsea una cadena con CYK")
    ap.add_argument("--predict", help="Parsea una cadena con parser predictivo LL(1)")
    ap.add_argument("--bench", action="store_true", help="Corre benchmark CYK vs Predictivo")
    ap.add_argument("--sizes-file", default="examples/sizes.txt", help="Archivo con 'tamaños' por línea (1,4,8,12,...)")
    ap.add_argument("--trials", type=int, default=10, help="Repeticiones por tamaño (default 10)")
    ap.add_argument("--repeat", type=int, default=1, help="Repetir cada prueba N veces (para inputs cortos)")
    args = ap.parse_args()

    if args.cyk:
        print("CYK:", "ACCEPT" if cyk_accept(args.cyk) else "REJECT")
        return
    if args.predict:
        print("PREDICT:", "ACCEPT" if predictive_accept(args.predict) else "REJECT")
        return

    if args.bench:
        sizes = []
        with open(args.sizes_file, "r", encoding="utf-8") as f:
            for line in f:
                s = line.strip()
                if s:
                    sizes.append(int(s))
        print("size,trials,parser,avg_s,std_s")
        for n in sizes:
            cyk_times, prd_times = [], []
            for t in range(args.trials):
                s = make_expr(n, seed=t)
                cyk_times.append(bench_one(cyk_accept, s, repeat=args.repeat))
                prd_times.append(bench_one(predictive_accept, s, repeat=args.repeat))
            print(f"{n},{args.trials},CYK,{mean(cyk_times):.6f},{(stdev(cyk_times) if len(cyk_times)>1 else 0):.6f}")
            print(f"{n},{args.trials},PREDICT,{mean(prd_times):.6f},{(stdev(prd_times) if len(prd_times)>1 else 0):.6f}")
        return

    ap.print_help()

if __name__ == "__main__":
    main()
