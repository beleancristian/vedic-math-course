"""5.02 - Fracții: adunare și scădere prin vertical și încrucișat, comparare prin produse în cruce, simplificare."""
from fractions import Fraction
from math import gcd

from nucleu import concept


def _fr(f):
    """Fracția scrisă cu bară oblică; dacă trece de 1, și cu întregii: 22/15 (1 7/15)."""
    if f.numerator > f.denominator:
        intregi, rest = divmod(f.numerator, f.denominator)
        return f"{f.numerator}/{f.denominator} ({intregi} {rest}/{f.denominator})"
    return f"{f.numerator}/{f.denominator}"


def _mixt(f):
    """Număr cu întregi, scris ca la școală: 10 2/15 (fără parte întreagă: doar fracția)."""
    intregi, rest = divmod(f.numerator, f.denominator)
    if intregi == 0:
        return f"{rest}/{f.denominator}"
    return f"{intregi} {rest}/{f.denominator}"


def _fractie_proprie(rng, numitori):
    """a/b ireductibilă, cu 1 ≤ a < b, b ales din ``numitori``."""
    b = rng.choice(numitori)
    while True:
        a = rng.randint(1, b - 1)
        if gcd(a, b) == 1:
            return a, b


def _pereche_prima(rng, numitori):
    """Două fracții proprii ireductibile cu numitori diferiți și primi între ei."""
    while True:
        a, b = _fractie_proprie(rng, numitori)
        c, d = _fractie_proprie(rng, numitori)
        if b != d and gcd(b, d) == 1:
            return a, b, c, d


@concept("5.02")
def ex_5_02(nivel, rng, i=0):
    """Fracții prin vertical și încrucișat: a/b ± c/d = (a·d ± b·c) / (b·d).

    Toate fracțiile din enunț sunt ireductibile și proprii (numărătorul mai mic decât numitorul).
    Ușor: a/b + c/d, numitori în 2..9, diferiți și primi între ei (rezultatul iese direct ireductibil),
          fără ambele numărătoare 1 (acelea sunt la orale);
          la adunări, numitorul mai mic se scrie primul (2/3 + 4/5 și 4/5 + 2/3 sunt același exercițiu).
    Mediu, pe rând (i % 2): a/b − c/d cu aceiași numitori ca la ușor, rezultat pozitiv, fără ambele numărătoare 1;
          „care e mai mare", numitori diferiți în 5..12, numărătoare diferite (altfel se vede din ochi),
          fracțiile la cel mult 1/10 una de alta;
          numitorul mai mic se scrie primul; răspunsul dă și cele două produse în cruce.
    Greu, trei familii pe rând (i % 3):
          simplificare: p/q ireductibilă (q în 3..12) amplificată cu k compus, din {4, 6, 8, 9, 12, 14, 15, 16, 18}
          (se simplifică de obicei în doi pași, cu regulile de divizibilitate);
          adunare sau scădere cu numitori care au un divizor comun (numitori în 4..20, divizorul comun
          cel puțin 2, niciunul nu îl cuprinde pe celălalt), rezultat pozitiv, simplificat până la capăt;
          numere cu întregi (întregi în 1..9), adunare sau scădere, numitori ca la ușor, rezultat pozitiv.
    Oral: 1/b + 1/d sau 1/b − 1/d, b < d în 2..9, primi între ei.
    Enunțurile au cuvinte („Adună", „Scade" ...), ca testul general să nu le citească drept împărțiri.
    """
    numitori = list(range(2, 10))
    if nivel == "oral":
        while True:
            b, d = sorted(rng.sample(numitori, 2))
            if gcd(b, d) == 1:
                break
        if rng.random() < 0.5:
            return {"enunt": f"Cât fac 1/{b} + 1/{d}?", "raspuns": _fr(Fraction(1, b) + Fraction(1, d))}
        return {"enunt": f"Cât fac 1/{b} − 1/{d}?", "raspuns": _fr(Fraction(1, b) - Fraction(1, d))}
    if nivel == "usor":
        a, b, c, d = _pereche_prima(rng, numitori)
        while a == c == 1:
            a, b, c, d = _pereche_prima(rng, numitori)
        if b > d:
            a, b, c, d = c, d, a, b
        return {"enunt": f"Adună: {a}/{b} + {c}/{d}", "raspuns": _fr(Fraction(a, b) + Fraction(c, d))}
    if nivel == "mediu":
        if i % 2 == 0:
            while True:
                a, b, c, d = _pereche_prima(rng, numitori)
                if Fraction(a, b) > Fraction(c, d) and not a == c == 1:
                    return {"enunt": f"Scade: {a}/{b} − {c}/{d}", "raspuns": _fr(Fraction(a, b) - Fraction(c, d))}
        while True:
            a, b = _fractie_proprie(rng, list(range(5, 13)))
            c, d = _fractie_proprie(rng, list(range(5, 13)))
            if b < d and a != c and abs(Fraction(a, b) - Fraction(c, d)) <= Fraction(1, 10):
                mare = f"{a}/{b}" if Fraction(a, b) > Fraction(c, d) else f"{c}/{d}"
                return {"enunt": f"Care e mai mare: {a}/{b} sau {c}/{d}?",
                        "raspuns": f"{mare} ({a * d} față de {c * b})"}
    familie = i % 3
    if familie == 0:
        p, q = _fractie_proprie(rng, list(range(3, 13)))
        k = rng.choice((4, 6, 8, 9, 12, 14, 15, 16, 18))
        return {"enunt": f"Simplifică: {p * k}/{q * k}", "raspuns": f"{p}/{q}"}
    if familie == 1:
        while True:
            a, b = _fractie_proprie(rng, list(range(4, 21)))
            c, d = _fractie_proprie(rng, list(range(4, 21)))
            if gcd(b, d) >= 2 and b % d and d % b:
                break
        if rng.random() < 0.5:
            if b > d:
                a, b, c, d = c, d, a, b
            return {"enunt": f"Adună: {a}/{b} + {c}/{d}", "raspuns": _fr(Fraction(a, b) + Fraction(c, d))}
        if Fraction(a, b) < Fraction(c, d):
            a, b, c, d = c, d, a, b
        return {"enunt": f"Scade: {a}/{b} − {c}/{d}", "raspuns": _fr(Fraction(a, b) - Fraction(c, d))}
    while True:
        a, b, c, d = _pereche_prima(rng, numitori)
        m, n = rng.randint(1, 9), rng.randint(1, 9)
        x, y = m + Fraction(a, b), n + Fraction(c, d)
        if rng.random() < 0.5:
            if b > d:
                a, b, c, d, m, n = c, d, a, b, n, m
            return {"enunt": f"Adună: {m} {a}/{b} + {n} {c}/{d}", "raspuns": _mixt(x + y)}
        if x > y:
            return {"enunt": f"Scade: {m} {a}/{b} − {n} {c}/{d}", "raspuns": _mixt(x - y)}
