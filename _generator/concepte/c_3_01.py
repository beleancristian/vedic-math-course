"""3.01 - Împărțirea la 10, 100, 5, 25, 50: dublezi (sau dublezi de două ori) și împarți la 10 sau 100."""
from fractions import Fraction

from nucleu import concept


def _zecimal(fr):
    """Un număr zecimal finit scris cu virgulă, exact: Fraction(23, 5) -> "4,6", Fraction(47) -> "47"."""
    k = 0
    while (10 ** k) % fr.denominator:
        k += 1
    val = fr.numerator * (10 ** k // fr.denominator)
    if k == 0:
        return str(val)
    s = str(abs(val)).rjust(k + 1, "0")
    intreg, zec = s[:-k], s[-k:].rstrip("0")
    return ("-" if val < 0 else "") + intreg + ("," + zec if zec else "")


@concept("3.01")
def ex_3_01(nivel, rng, i=0):
    """Împărțirea la 5, 25, 50 prin dublare și mutarea pe tije (÷ 10, ÷ 100).

    Ușor: a ÷ 5, a multiplu de 5 în 55..495 (peste tabla înmulțirii), fără multiplii lui 100.
    Mediu: două familii, pe rând (i % 2): a ÷ 25 cu a = 25·q, q în 7..80 (175..2000);
           a ÷ 50 cu a = 50·q, q impar în 3..79 (150..3950). Toate exacte, fără multiplii lui 100
           (400 ÷ 25 sau 2200 ÷ 50 se văd fără metodă).
    Greu: trei familii, pe rând (i % 3), cu câtul și restul (a nu se împarte exact):
          a ÷ 5 cu a în 51..999; a ÷ 25 cu a în 26..399; a ÷ 50 cu a în 51..999.
          Fără virgulă (zecimalele vin în Y; decizia lui Cristian, 22 septembrie 2026).
    Oral: a ÷ 5, a multiplu de 5 în 55..195, fără 100.
    Răspunsul: câtul, calculat exact; la greu, "cât rest r".
    """
    def ex(a, d):
        return {"enunt": f"{a} ÷ {d}", "raspuns": _zecimal(Fraction(a, d))}
    if nivel in ("usor", "oral"):
        hi = 99 if nivel == "usor" else 39
        while True:
            a = 5 * rng.randint(11, hi)
            if a % 100:
                return ex(a, 5)
    if nivel == "mediu":
        if i % 2 == 0:
            while True:
                q = rng.randint(7, 80)
                if q % 4:
                    return ex(25 * q, 25)
        return ex(50 * (2 * rng.randint(1, 39) + 1), 50)
    d, lo, hi = ((5, 51, 999), (25, 26, 399), (50, 51, 999))[i % 3]
    while True:
        a = rng.randint(lo, hi)
        if a % d:
            return {"enunt": f"Câtul și restul: {a} ÷ {d}", "raspuns": f"{a // d} rest {a % d}"}
