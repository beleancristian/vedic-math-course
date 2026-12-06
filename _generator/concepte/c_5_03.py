"""5.03 - Înmulțirea binoamelor și pătratul binomului: vertical și încrucișat cu litere; pătratul prin duplex."""
from math import gcd

from nucleu import concept


def _polinom(a, b, c):
    """ax² + bx + c scris ca în fișe: coeficientul 1 nu se scrie, termenii zero lipsesc, minus cu −."""
    bucati = []
    for coef, lit in ((a, "x²"), (b, "x"), (c, "")):
        if coef == 0:
            continue
        mod = abs(coef)
        text = f"{'' if mod == 1 and lit else mod}{lit}"
        if not bucati:
            bucati.append(text if coef > 0 else f"−{text}")
        else:
            bucati.append(f"{'+' if coef > 0 else '−'} {text}")
    return " ".join(bucati)


def _binom(p, m):
    """px + m scris: (x + 3), (2x − 5)."""
    return f"({'' if p == 1 else p}x {'+' if m > 0 else '−'} {abs(m)})"


def _produs(p, m, q, n):
    """(px + m)(qx + n) = pq·x² + (pn + mq)·x + mn."""
    return {"enunt": _binom(p, m) + _binom(q, n), "raspuns": _polinom(p * q, p * n + m * q, m * n)}


def _patrat(p, m):
    """(px + m)² prin duplex: p²x², 2pm·x, m²."""
    return {"enunt": _binom(p, m) + "²", "raspuns": _polinom(p * p, 2 * p * m, m * m)}


@concept("5.03")
def ex_5_03(nivel, rng, i=0):
    """Vertical (primii termeni), încrucișat (suma produselor în cruce), vertical (ultimii termeni).

    Ușor: (x + a)(x + b), a < b în 1..9 (fără a = b: acela e pătratul, la greu).
    Mediu, pe rând (i % 2): (x + a)(x − b), a, b în 1..9, a ≠ b (fără suma și diferența, unde crucea dă zero);
          (ax + b)(cx + d), a în 1..5, c în 2..5, b, d în 1..9, fiecare binom fără divizor comun (fără 2x + 8);
          perechea se scrie o singură dată (fără inversul ei).
    Greu, trei familii pe rând (i % 3), prin duplex: (x + a)² sau (x − a)², a în 2..12; (ax + b)² și (ax − b)²,
          a în 2..5, b în 1..9, a și b fără divizor comun (fără 3x + 9).
    Oral: (x + a)(x + b), a < b în 1..7.
    """
    if nivel in ("usor", "oral"):
        a, b = sorted(rng.sample(range(1, 10 if nivel == "usor" else 8), 2))
        return _produs(1, a, 1, b)
    if nivel == "mediu":
        if i % 2 == 0:
            a, b = rng.sample(range(1, 10), 2)
            return _produs(1, a, 1, -b)
        while True:
            a, c = rng.randint(1, 5), rng.randint(2, 5)
            b, d = rng.randint(1, 9), rng.randint(1, 9)
            if (a, b) < (c, d) and gcd(a, b) == 1 and gcd(c, d) == 1:
                return _produs(a, b, c, d)
    familie = i % 3
    if familie == 0:
        return _patrat(1, rng.choice((1, -1)) * rng.randint(2, 12))
    while True:
        a, b = rng.randint(2, 5), rng.randint(1, 9)
        if gcd(a, b) == 1:
            return _patrat(a, b if familie == 1 else -b)
