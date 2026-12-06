"""5.06 - Sisteme de două ecuații: prin adunare și prin scădere, regula încrucișată și cazurile care se văd din coeficienți."""
from fractions import Fraction

from nucleu import concept


def _nr(v):
    return f"−{-v}" if v < 0 else str(v)


def _ecuatie(a, b, c):
    """ax + by = c scris ca în fișe: "2x − 3y = −4", "x + y = 10", "−x + 5y = 7"."""
    if a == 1:
        st = "x"
    elif a == -1:
        st = "−x"
    else:
        st = f"{_nr(a)}x"
    coef = "" if abs(b) == 1 else str(abs(b))
    st += f" + {coef}y" if b > 0 else f" − {coef}y"
    return f"{st} = {_nr(c)}"


def _sistem(a, b, d, e, x, y, pas=""):
    """Sistemul ax + by = c, dx + ey = f cu soluția (x, y), verificat prin înlocuire și cu determinantul nenul
    (deci soluția e singura)."""
    c, f = a * x + b * y, d * x + e * y
    assert a * e - b * d != 0, "sistemul nu are o singură soluție"
    # regula încrucișată (Transpune și aplică), calculată separat, trebuie să dea aceeași soluție
    numitor = b * d - a * e
    assert Fraction(b * f - c * e, numitor) == x and Fraction(c * d - a * f, numitor) == y
    assert a * x + b * y == c and d * x + e * y == f
    raspuns = f"x = {_nr(x)}; y = {_nr(y)}" + (f" ({pas})" if pas else "")
    return {"enunt": f"{_ecuatie(a, b, c)} și {_ecuatie(d, e, f)}", "raspuns": raspuns}


def _suma_diferenta(rng, hi):
    """x + y = s și x − y = d, x > y ≥ 1."""
    while True:
        x, y = rng.randint(2, hi), rng.randint(1, hi - 1)
        if x > y:
            return _sistem(1, 1, 1, -1, x, y, f"({x + y} + {x - y}) ÷ 2 = {x}")


def _general(rng, lo, hi, cu_negative):
    """ax + by = c, dx + ey = f cu coeficienți mici; cu negative la greu. Fără coeficienți schimbați între ele
    și fără rapoarte egale (acelea au familiile lor)."""
    valori = [v for v in range(-hi, hi + 1) if v] if cu_negative else list(range(lo, hi + 1))
    sol = [v for v in range(-9, 10) if v] if cu_negative else list(range(1, 10))
    while True:
        a, b, d, e = (rng.choice(valori) for _ in range(4))
        x, y = rng.choice(sol), rng.choice(sol)
        if a * e - b * d == 0 or (a == e and b == d) or (a == 1 and b == 1 and d == 1 and abs(e) == 1):
            continue
        if cu_negative and min(a, b, d, e, x, y) > 0:
            continue
        return _sistem(a, b, d, e, x, y)


def _schimbati(rng, lo, hi, sol_lo, sol_hi):
    """ax + by = c și bx + ay = d (coeficienții schimbați): adunate dau (a + b)(x + y), scăzute (a − b)(x − y)."""
    while True:
        a, b = rng.randint(lo, hi), rng.randint(lo, hi)
        x, y = rng.randint(sol_lo, sol_hi), rng.randint(sol_lo, sol_hi)
        if a != b and x != y and x and y:
            return _sistem(a, b, b, a, x, y, f"x + y = {_nr(x + y)} și x − y = {_nr(x - y)}")


def _raport(rng):
    """Dacă unu e în raport, celălalt e zero: coeficienții unei necunoscute sunt în același raport ca termenii liberi,
    deci cealaltă necunoscută e 0. Jumătate cu x = 0, jumătate cu y = 0."""
    while True:
        p, q = rng.randint(2, 19), rng.randint(2, 19)       # coeficienții necunoscutei care rămâne
        k = rng.randint(2, 9)                                # valoarea ei
        r, s = rng.randint(2, 29), rng.randint(2, 29)        # coeficienții necunoscutei care e zero
        if p == q or p * s == q * r:
            continue
        if rng.random() < 0.5:
            return _sistem(r, p, s, q, 0, k, f"{p} și {q} sunt în raportul lui {p * k} și {q * k}")
        return _sistem(p, r, q, s, k, 0, f"{p} și {q} sunt în raportul lui {p * k} și {q * k}")


@concept("5.06")
def ex_5_06(nivel, rng, i=0):
    """Sisteme de două ecuații cu două necunoscute, cu soluții întregi, verificate prin înlocuire.

    Ușor: x + y = s și x − y = d, cu x > y ≥ 1, x în 2..20 (prin adunare și prin scădere).
    Mediu, pe rând (i % 2): general cu coeficienți în 1..5 și soluții în 1..9 (fără cazul de la ușor);
          coeficienți schimbați ax + by = c, bx + ay = d, a ≠ b în 2..9, soluții în 1..9, x ≠ y.
    Greu, pe rând (i % 3): general cu coeficienți în −6..6 fără 0 și soluții în −9..9 fără 0, cel puțin un negativ;
          raportul (o necunoscută e 0: coeficienții celeilalte, 2..19, în același raport ca termenii liberi);
          coeficienți schimbați mari (11..49) cu soluții în −9..9.
    Oral: x + y = s și x − y = d, cu x > y ≥ 1, x ≤ 12.
    Se exclud sistemele fără soluție unică (determinant 0). Răspunsul: x și y, cu pasul-cheie unde ajută.
    """
    if nivel == "usor":
        return _suma_diferenta(rng, 20)
    if nivel == "oral":
        return _suma_diferenta(rng, 12)
    if nivel == "mediu":
        return _general(rng, 1, 5, False) if i % 2 == 0 else _schimbati(rng, 2, 9, 1, 9)
    familie = i % 3
    if familie == 0:
        return _general(rng, 1, 6, True)
    if familie == 1:
        return _raport(rng)
    return _schimbati(rng, 11, 49, -9, 9)
