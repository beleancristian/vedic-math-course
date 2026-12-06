"""4.07 - Pătratul general prin duplex: de la stânga la dreapta, „ce am, ori 10, plus duplexul nou"."""
from nucleu import concept


def _patrat(n):
    return {"enunt": f"{n}²", "raspuns": str(n * n)}


@concept("4.07")
def ex_4_07(nivel, rng, i=0):
    """Pătratul oricărui număr prin duplexuri, de la stânga la dreapta.

    Ușor: ab², a în 1..8 și b în 1..4 (ultimul duplex are o singură cifră, duplexurile sunt mici).
    Mediu: ab², a în 1..8 și b în 6..9 (duplexuri mari, fiecare pas adună un număr de două cifre).
    Greu: abc², a în 1..3, b în 1..6, c în {1, 2, 3, 4, 6}, fără 111..116 (sunt pentru baza 100, 4.05).
    Oral: două familii, pe rând (i % 2): „Duplexul lui ab", a ≤ b, cifre 1..9 (răspuns 2·a·b);
          ab², a în 1..6 și b în 1..3.
    Se exclude: cifra 0 (număr rotund sau zero la mijloc); ultima cifră 5 (are drumul ei, 2.07);
    91..99 (baza 100, 4.05). Numerele 41..59 rămân (vezi fișa, secțiunea 12).
    Răspunsul: pătratul; la duplex, dublul produsului celor două cifre.
    """
    if nivel == "usor":
        return _patrat(10 * rng.randint(1, 8) + rng.randint(1, 4))
    if nivel == "mediu":
        return _patrat(10 * rng.randint(1, 8) + rng.randint(6, 9))
    if nivel == "greu":
        while True:
            a, b, c = rng.randint(1, 3), rng.randint(1, 6), rng.choice((1, 2, 3, 4, 6))
            if not (a == 1 and b == 1):
                return _patrat(100 * a + 10 * b + c)
    if i % 2 == 0:
        a, b = sorted((rng.randint(1, 9), rng.randint(1, 9)))
        return {"enunt": f"Duplexul lui {a}{b}", "raspuns": str(2 * a * b)}
    return _patrat(10 * rng.randint(1, 6) + rng.randint(1, 3))
