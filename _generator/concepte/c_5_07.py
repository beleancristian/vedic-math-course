"""5.07 - Triplete pitagorice: trei numere întregi cu a² + b² = c², recunoscute, completate, generate și combinate."""
from math import isqrt

from nucleu import concept

PRIMITIVE = ((3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (12, 35, 37), (9, 40, 41))


def _triplete(c_max):
    """Toate tripletele (a, b, c), a < b < c ≤ c_max, găsite prin căutare (nu din listă)."""
    out = []
    for c in range(5, c_max + 1):
        for a in range(3, c):
            b2 = c * c - a * a
            b = isqrt(b2)
            if b * b == b2 and a < b:
                out.append((a, b, c))
    return out


TRIPLETE_50 = _triplete(50)


def _e_triplet(a, b, c):
    return a * a + b * b == c * c


def _verificare(a, b, c):
    """Rândul de verificare: 21² + 20² = 441 + 400 = 841 = 29²."""
    assert _e_triplet(a, b, c)
    return f"{a}² + {b}² = {a * a} + {b * b} = {c * c} = {c}²"


def _e_triplet_intrebare(rng, i):
    """E (a, b, c) triplet? Jumătate da, jumătate aproape (o singură cifră mutată cu 1 sau 2)."""
    a, b, c = rng.choice(TRIPLETE_50)
    if i % 2 == 0:
        return {"enunt": f"Este ({a}, {b}, {c}) un triplet pitagoric?",
                "raspuns": f"da: {a * a} + {b * b} = {c * c}"}
    while True:
        poz, d = rng.randrange(3), rng.choice((-2, -1, 1, 2))
        t = [a, b, c]
        t[poz] += d
        x, y, z = t
        if 2 <= x < y < z and not _e_triplet(x, y, z):
            break
    return {"enunt": f"Este ({x}, {y}, {z}) un triplet pitagoric?",
            "raspuns": f"nu: {x * x} + {y * y} = {x * x + y * y}, dar {z}² = {z * z}"}


def _completeaza(rng, c_max, oral=False):
    """Un număr lipsă dintr-un triplet: multiplu al unui triplet cunoscut."""
    while True:
        p = rng.choice(PRIMITIVE[:4])
        k = rng.randint(1, c_max // p[2])
        t = tuple(k * v for v in p)
        if oral or k > 1:
            break
    poz = rng.randrange(3)
    arata = ["?" if j == poz else str(v) for j, v in enumerate(t)]
    lipsa = t[poz]
    if oral:
        return {"enunt": f"Completează tripletul: {', '.join(arata)}", "raspuns": str(lipsa)}
    return {"enunt": f"Completează tripletul: ({', '.join(arata)})",
            "raspuns": f"{lipsa} ({k} × ({p[0]}, {p[1]}, {p[2]}))"}


def _din_m_n(rng):
    """Tripletul din (m, n): m² − n², 2mn, m² + n²."""
    m = rng.randint(2, 9)
    n = rng.randint(1, m - 1)
    a, b, c = m * m - n * n, 2 * m * n, m * m + n * n
    return {"enunt": f"Construiește tripletul din m = {m} și n = {n}",
            "raspuns": f"({a}, {b}, {c}): {_verificare(a, b, c)}"}


def _inapoi_la_m_n(rng):
    """Din ce (m, n) vine tripletul (m² − n², 2mn, m² + n²)? Tripletul e dat în ordinea formulei."""
    m = rng.randint(2, 9)
    n = rng.randint(1, m - 1)
    a, b, c = m * m - n * n, 2 * m * n, m * m + n * n
    return {"enunt": f"Din ce m și n vine tripletul ({a}, {b}, {c})?",
            "raspuns": f"m = {m}; n = {n} (m² + n² dă {c}; 2 × {m} × {n} = {b})"}


def _combina(rng):
    """Combinarea a două triplete (vertical și încrucișat): (|a·x − b·y|, a·y + b·x, c·z).
    Perechile din primele cinci primitive, fiecare o singură dată (ordinea nu schimbă rezultatul)."""
    j, k = sorted((rng.randrange(5), rng.randrange(5)))
    (a, b, c), (x, y, z) = PRIMITIVE[j], PRIMITIVE[k]
    u, v, w = abs(a * x - b * y), a * y + b * x, c * z
    assert u > 0 and _e_triplet(u, v, w)
    return {"enunt": f"Combină ({a}, {b}, {c}) cu ({x}, {y}, {z})",
            "raspuns": f"({u}, {v}, {w}): {_verificare(u, v, w)}"}


@concept("5.07")
def ex_5_07(nivel, rng, i=0):
    """Triplete pitagorice; fiecare răspuns e verificat cu a² + b² = c².

    Ușor: „Este (a, b, c) un triplet pitagoric?”, c ≤ 50; pe rând (i % 2) un triplet adevărat
          sau unul la care un număr e mutat cu 1 sau 2 și care nu mai e triplet (cel mai mic număr cel puțin 2).
    Mediu: completează tripletul (a, b, ?), (a, ?, c) sau (?, b, c), multiplu (k ≥ 2) al lui (3, 4, 5), (5, 12, 13),
          (8, 15, 17) sau (7, 24, 25), cu c ≤ 100.
    Greu, pe rând (i % 3): construiește tripletul din (m, n), 1 ≤ n < m ≤ 9; drumul invers, din triplet la (m, n);
          combinarea a două triplete din primele cinci primitive (și un triplet cu el însuși): (|a·x − b·y|, a·y + b·x, c·z).
    Oral: un număr lipsă dintr-un triplet mic, multiplu al celor patru de mai sus, c ≤ 30.
    """
    if nivel == "usor":
        return _e_triplet_intrebare(rng, i)
    if nivel == "mediu":
        return _completeaza(rng, 100)
    if nivel == "oral":
        return _completeaza(rng, 30, oral=True)
    return (_din_m_n, _inapoi_la_m_n, _combina)[i % 3](rng)
