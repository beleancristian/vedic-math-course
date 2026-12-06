"""5.01 - Ecuații într-un pas, doi pași, trei pași: desfaci pașii de la ultimul spre primul (Transpune și aplică)."""
from nucleu import concept


def _ec(stanga, dreapta, x):
    return {"enunt": f"{stanga} = {dreapta}", "raspuns": f"x = {x}"}


@concept("5.01")
def ex_5_01(nivel, rng, i=0):
    """Transpune și aplică: ce se adună trece dincolo ca scădere, ce se înmulțește trece ca împărțire, și invers.

    Toate soluțiile sunt numere naturale; x apare o singură dată.
    Ușor (un pas), patru familii pe rând (i % 4):
          x + a = b (a, x în 12..89); x − a = b (a în 12..89, b în 5..89);
          ax = b (a în 2..9, x în 3..12); x ÷ a = b (a în 2..9, b în 3..12).
    Mediu (doi pași), patru familii pe rând (i % 4):
          ax + b = c și ax − b = c (a în 2..9, x în 2..12, b în 3..30, c pozitiv);
          x ÷ a + b = c și x ÷ a − b = c (a în 2..9, x ÷ a în 2..12, b în 2..20 la plus, b în 1..(x ÷ a − 1) la minus).
    Greu (trei pași), trei familii pe rând (i % 3), fiecare cu plus sau minus la întâmplare:
          (ax ± b) ÷ c = d (a în 2..9, x în 2..12, c în 2..9, b în 1..20, ax ± b pozitiv și divizibil cu c);
          a(bx ± c) = d (a în 2..9, b în 2..9, x în 2..12, c în 1..15, bx − c pozitiv);
          ax ÷ b ± c = d (a în 2..9, b în 2..9, a ≠ b, x multiplu de b cu x ÷ b în 1..6, c în 1..20, d pozitiv).
    Oral (un pas, numere mici), pe rând (i % 2): x + a = b (a în 2..20, x în 2..30); ax = b (a în 2..9, x în 2..10).
    """
    if nivel == "oral":
        if i % 2 == 0:
            a, x = rng.randint(2, 20), rng.randint(2, 30)
            return _ec(f"x + {a}", x + a, x)
        a, x = rng.randint(2, 9), rng.randint(2, 10)
        return _ec(f"{a}x", a * x, x)
    if nivel == "usor":
        familie = i % 4
        if familie == 0:
            a, x = rng.randint(12, 89), rng.randint(12, 89)
            return _ec(f"x + {a}", x + a, x)
        if familie == 1:
            a, b = rng.randint(12, 89), rng.randint(5, 89)
            return _ec(f"x − {a}", b, a + b)
        if familie == 2:
            a, x = rng.randint(2, 9), rng.randint(3, 12)
            return _ec(f"{a}x", a * x, x)
        a, b = rng.randint(2, 9), rng.randint(3, 12)
        return _ec(f"x ÷ {a}", b, a * b)
    if nivel == "mediu":
        familie = i % 4
        if familie == 0:
            a, x, b = rng.randint(2, 9), rng.randint(2, 12), rng.randint(3, 30)
            return _ec(f"{a}x + {b}", a * x + b, x)
        if familie == 1:
            while True:
                a, x, b = rng.randint(2, 9), rng.randint(2, 12), rng.randint(3, 30)
                if a * x > b:
                    return _ec(f"{a}x − {b}", a * x - b, x)
        a, q = rng.randint(2, 9), rng.randint(2, 12)
        if familie == 2:
            b = rng.randint(2, 20)
            return _ec(f"x ÷ {a} + {b}", q + b, a * q)
        b = rng.randint(1, q - 1)
        return _ec(f"x ÷ {a} − {b}", q - b, a * q)
    familie = i % 3
    semn = rng.choice("+−")
    if familie == 0:
        while True:
            a, x, c, b = rng.randint(2, 9), rng.randint(2, 12), rng.randint(2, 9), rng.randint(1, 20)
            v = a * x + b if semn == "+" else a * x - b
            if v > 0 and v % c == 0:
                return _ec(f"({a}x {semn} {b}) ÷ {c}", v // c, x)
    if familie == 1:
        while True:
            a, b, x, c = rng.randint(2, 9), rng.randint(2, 9), rng.randint(2, 12), rng.randint(1, 15)
            v = b * x + c if semn == "+" else b * x - c
            if v > 0:
                return _ec(f"{a}({b}x {semn} {c})", a * v, x)
    while True:
        a, b = rng.randint(2, 9), rng.randint(2, 9)
        x, c = b * rng.randint(1, 6), rng.randint(1, 20)
        v = a * x // b + c if semn == "+" else a * x // b - c
        if a != b and v > 0:
            return _ec(f"{a}x ÷ {b} {semn} {c}", v, x)
