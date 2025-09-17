#!/usr/bin/env python3
from __future__ import annotations
import argparse
import cmath
import math
import statistics as stats
from dataclasses import dataclass
from typing import List, Tuple, Optional

@dataclass
class QuadraticResult:
    a: float
    b: float
    c: float
    discriminant: float
    roots: Tuple[complex, complex]
    vertex: Tuple[float, float]
    axis_of_symmetry: float
    nature: str

def solve_quadratic(a: float, b: float, c: float) -> QuadraticResult:
    if a == 0:
        raise ValueError("Coefficient 'a' must not be zero for a quadratic equation.")
    D = b*b - 4*a*c
    sqrtD = cmath.sqrt(D)
    x1 = (-b + sqrtD) / (2*a)
    x2 = (-b - sqrtD) / (2*a)
    xv = -b/(2*a)
    yv = a*xv*xv + b*xv + c
    if D > 0:
        nature = "Two distinct real roots"
    elif D == 0:
        nature = "One real repeated root"
    else:
        nature = "Two complex conjugate roots"
    return QuadraticResult(
        a=a, b=b, c=c, discriminant=D, roots=(x1, x2),
        vertex=(xv, yv), axis_of_symmetry=xv, nature=nature
    )

def nCr(n: int, r: int) -> int:
    if r < 0 or n < 0 or r > n:
        return 0
    return math.comb(n, r)

def nPr(n: int, r: int) -> int:
    if r < 0 or n < 0 or r > n:
        return 0
    return math.perm(n, r)

def binomial_pmf(n: int, k: int, p: float) -> float:
    if not (0 <= p <= 1):
        raise ValueError("p must be within [0,1].")
    if k < 0 or k > n:
        return 0.0
    return nCr(n, k) * (p**k) * ((1-p)**(n-k))

def binomial_cdf(n: int, k: int, p: float) -> float:
    return sum(binomial_pmf(n, i, p) for i in range(0, k+1))

@dataclass
class SummaryStats:
    count: int
    mean: float
    median: float
    modes: List[float]
    variance_sample: Optional[float]
    stdev_sample: Optional[float]
    variance_population: float
    stdev_population: float
    q1: Optional[float]
    q3: Optional[float]
    iqr: Optional[float]
    min_val: float
    max_val: float

def quartiles(data: List[float]):
    if len(data) < 2:
        return (None, None, None)
    ds = sorted(data)
    mid = len(ds)//2
    if len(ds) % 2 == 0:
        lower = ds[:mid]
        upper = ds[mid:]
    else:
        lower = ds[:mid]
        upper = ds[mid+1:]
    def median(xs):
        n = len(xs)
        if n == 0: return None
        m = n//2
        if n % 2 == 0:
            return (xs[m-1]+xs[m])/2
        else:
            return xs[m]
    q1 = median(lower)
    q3 = median(upper)
    iqr = (q3 - q1) if (q1 is not None and q3 is not None) else None
    return (q1, q3, iqr)

def summarize(data: List[float]) -> SummaryStats:
    if len(data) == 0:
        raise ValueError("No data provided.")
    count = len(data)
    mean = stats.fmean(data)
    median = stats.median(data)
    try:
        modes = stats.multimode(data)
    except Exception:
        modes = [stats.mode(data)]
    var_pop = stats.pvariance(data)
    stdev_pop = stats.pstdev(data)
    if count >= 2:
        var_s = stats.variance(data)
        stdev_s = stats.stdev(data)
    else:
        var_s = None
        stdev_s = None
    q1, q3, iqr = quartiles(data)
    return SummaryStats(
        count=count, mean=mean, median=median, modes=modes,
        variance_sample=var_s, stdev_sample=stdev_s,
        variance_population=var_pop, stdev_population=stdev_pop,
        q1=q1, q3=q3, iqr=iqr, min_val=min(data), max_val=max(data)
    )

def parse_args():
    import argparse
    parser = argparse.ArgumentParser(prog="math-solver",
        description="Math Solver: Quadratic equations, probability, and basic statistics.")
    sub = parser.add_subparsers(dest="command", required=True)

    pq = sub.add_parser("quadratic", help="Solve ax^2 + bx + c = 0")
    pq.add_argument("--a", type=float, required=True)
    pq.add_argument("--b", type=float, required=True)
    pq.add_argument("--c", type=float, required=True)

    pp = sub.add_parser("prob", help="Probability calculators")
    subprob = pp.add_subparsers(dest="prob_cmd", required=True)

    p_ncr = subprob.add_parser("ncr", help="Combinations nCr")
    p_ncr.add_argument("-n", type=int, required=True)
    p_ncr.add_argument("-r", type=int, required=True)

    p_npr = subprob.add_parser("npr", help="Permutations nPr")
    p_npr.add_argument("-n", type=int, required=True)
    p_npr.add_argument("-r", type=int, required=True)

    p_binom = subprob.add_parser("binom", help="Binomial probability")
    p_binom.add_argument("-n", type=int, required=True)
    p_binom.add_argument("-k", type=int, required=True)
    p_binom.add_argument("-p", type=float, required=True)
    p_binom.add_argument("--cdf", action="store_true")

    ps = sub.add_parser("stats", help="Descriptive statistics")
    grp = ps.add_mutually_exclusive_group(required=True)
    grp.add_argument("--data", nargs="+", type=float)
    grp.add_argument("--from-file", type=str)

    return parser.parse_args()

def load_data_from_file(path: str):
    import csv
    nums = []
    with open(path, "r", encoding="utf-8") as f:
        try:
            reader = csv.reader(f)
            for row in reader:
                for cell in row:
                    cell = cell.strip()
                    if cell:
                        nums.append(float(cell))
        except Exception:
            f.seek(0)
            for line in f:
                line=line.strip()
                if line:
                    nums.append(float(line))
    return nums

def main():
    args = parse_args()
    if args.command == "quadratic":
        res = solve_quadratic(args.a, args.b, args.c)
        print(f"Quadratic: a={res.a:.6g}, b={res.b:.6g}, c={res.c:.6g}")
        print(f"Discriminant: {res.discriminant:.6g}  → {res.nature}")
        r1, r2 = res.roots
        def fmt(z):
            if abs(z.imag) < 1e-12:
                return f"{z.real:.6g}"
            sign = '+' if z.imag >= 0 else '-'
            return f"{z.real:.6g} {sign} {abs(z.imag):.6g}i"
        print(f"Roots: x1 = {fmt(r1)}, x2 = {fmt(r2)}")
        xv, yv = res.vertex
        print(f"Vertex: ({xv:.6g}, {yv:.6g})  |  Axis of symmetry: x = {res.axis_of_symmetry:.6g}")

    elif args.command == "prob":
        if args.prob_cmd == "ncr":
            print(nCr(args.n, args.r))
        elif args.prob_cmd == "npr":
            print(nPr(args.n, args.r))
        elif args.prob_cmd == "binom":
            if args.cdf:
                print(f"{binomial_cdf(args.n, args.k, args.p):.10f}")
            else:
                print(f"{binomial_pmf(args.n, args.k, args.p):.10f}")

    elif args.command == "stats":
        data = args.data if args.data is not None else load_data_from_file(args.from_file)
        res = summarize(data)
        print("Count:", res.count)
        print("Mean:", f"{res.mean:.6g}")
        print("Median:", f"{res.median:.6g}")
        print("Modes:", ", ".join(f"{m:.6g}" for m in res.modes))
        if res.variance_sample is not None:
            print("Sample Variance:", f"{res.variance_sample:.6g}")
            print("Sample Std Dev:", f"{res.stdev_sample:.6g}")
        print("Population Variance:", f"{res.variance_population:.6g}")
        print("Population Std Dev:", f"{res.stdev_population:.6g}")
        if res.q1 is not None:
            print("Q1:", f"{res.q1:.6g}", "  Q3:", f"{res.q3:.6g}", "  IQR:", f"{res.iqr:.6g}")
        print("Min:", f"{res.min_val:.6g}", "  Max:", f"{res.max_val:.6g}")

if __name__ == "__main__":
    main()
