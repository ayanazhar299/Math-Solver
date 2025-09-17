# Math Solver (Quadratic • Probability • Statistics)
A student-friendly Python CLI that helps with **quadratic equations**, **basic probability**, and **descriptive statistics**.

## ✨ Features
- **Quadratic:** discriminant, nature of roots, exact roots (real or complex), vertex, and axis of symmetry
- **Probability:** `nCr`, `nPr`, and **Binomial** `pmf` / `cdf`
- **Statistics:** mean, median, (multi)mode, population & sample variance/σ, quartiles & IQR, min/max

## 📦 Run locally
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install --upgrade pip
# no external dependencies required
```

## ▶️ Usage
```bash
# Quadratic
python -m math_solver quadratic --a 1 --b -3 --c 2
python -m math_solver quadratic --a 1 --b 2 --c 5  # complex roots

# Probability
python -m math_solver prob ncr -n 5 -r 2
python -m math_solver prob npr -n 5 -r 2
python -m math_solver prob binom -n 10 -k 3 -p 0.4
python -m math_solver prob binom -n 10 -k 3 -p 0.4 --cdf  # P(X <= 3)

# Statistics
python -m math_solver stats --data 1 2 2 3 4 5
python -m math_solver stats --from-file data.txt  # one number per line or CSV
```

## 📁 Structure
```
math-solver/
├─ math_solver/
│  ├─ __init__.py
│  └─ __main__.py   # CLI entry point (python -m math_solver ...)
└─ README.md
```

## 🧪 Examples
### Quadratic
```
$ python -m math_solver quadratic -a 1 -b -3 -c 2
Discriminant: 1.0  → Two distinct real roots
Roots: x1 = 2, x2 = 1
Vertex: (1.5, -0.25)  |  Axis of symmetry: x = 1.5
```

### Probability
```
$ python -m math_solver prob ncr -n 5 -r 2
10

$ python -m math_solver prob binom -n 10 -k 3 -p 0.4
0.2149908480
```

### Statistics
```
$ python -m math_solver stats --data 1 2 2 3 4 5
Count: 6
Mean: 2.83333
Median: 2.5
Modes: 2
Sample Variance: 1.76667
Sample Std Dev: 1.32916
Population Variance: 1.47222
Population Std Dev: 1.21268
Q1: 1.5   Q3: 4   IQR: 2.5
Min: 1   Max: 5
```

## ✅ Notes
- Python **3.9+** recommended (uses `math.comb` and `math.perm`).
- No external libraries required.
- Designed for students: readable output and careful edge-case handling.

---
Made with ❤️ by Aayan.
