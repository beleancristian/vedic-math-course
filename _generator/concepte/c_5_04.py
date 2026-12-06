"""5.04 - Factorizarea trinoamelor simple: primul cu primul, ultimul cu ultimul, iar crucea trebuie să dea termenul din mijloc."""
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
    return f"({'' if p == 1 else p}x {'+' if m > 0 else '−'} {abs(m)})"


def _ex(p, m, q, n):
    """Trinomul (px + m)(qx + n) în enunț; factorii în răspuns, cel cu coeficientul mai mare la x primul,
    apoi cel cu plus înaintea celui cu minus, apoi numărul mai mic înainte."""
    f1, f2 = sorted([(p, m), (q, n)], key=lambda t: (-t[0], t[1] < 0, abs(t[1])))
    return {"enunt": _polinom(p * q, p * n + m * q, m * n), "raspuns": _binom(*f1) + _binom(*f2)}


@concept("5.04")
def ex_5_04(nivel, rng, i=0):
    """x² + sx + p = (x + m)(x + n) când m + n = s și m·n = p; la ax² + bx + c, crucea trebuie să dea b.

    Ușor: x² + sx + p cu factorii (x + m)(x + n), m ≠ n în 1..9.
    Mediu, pe rând (i % 2): (x − m)(x − n), m ≠ n în 1..9 (trinom cu minus la mijloc, plus la sfârșit);
          (x + m)(x − n), m ≠ n în 1..9 (trinom cu minus la sfârșit; fără m = n, unde mijlocul dispare).
    Greu: ax² + bx + c cu a în 2..5, din (px + m)(qx + n) cu p·q = a, m, n în 1..9, iar px + m și qx + n
          fără divizor comun (deci trinomul nu are un factor comun de scos înainte) și diferiți (fără pătrate).
    Oral: x² + sx + p cu m ≠ n în 1..7.
    """
    if nivel in ("usor", "oral"):
        m, n = rng.sample(range(1, 10 if nivel == "usor" else 8), 2)
        return _ex(1, m, 1, n)
    if nivel == "mediu":
        m, n = rng.sample(range(1, 10), 2)
        return _ex(1, -m, 1, -n) if i % 2 == 0 else _ex(1, m, 1, -n)
    while True:
        p, q = rng.choice(((2, 1), (3, 1), (4, 1), (2, 2), (5, 1)))
        m, n = rng.randint(1, 9), rng.randint(1, 9)
        if gcd(p, m) == 1 and gcd(q, n) == 1 and (p, m) != (q, n):
            return _ex(p, m, q, n)
