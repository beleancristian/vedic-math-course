"""3.02 - Împărțirea la 4 și 8 prin înjumătățire: ÷ 4 = două înjumătățiri, ÷ 8 = trei."""
from fractions import Fraction

from nucleu import concept


def _zecimal(fr):
    """Un număr zecimal finit scris cu virgulă, exact: Fraction(375, 4) -> "93,75"."""
    k = 0
    while (10 ** k) % fr.denominator:
        k += 1
    val = fr.numerator * (10 ** k // fr.denominator)
    if k == 0:
        return str(val)
    s = str(val).rjust(k + 1, "0")
    intreg, zec = s[:-k], s[-k:].rstrip("0")
    return intreg + ("," + zec if zec else "")


@concept("3.02")
def ex_3_02(nivel, rng, i=0):
    """Împărțirea la 4 și la 8 prin înjumătățiri repetate.

    Ușor: a ÷ 4 exact, a în 44..196 (peste tabla înmulțirii).
    Mediu: a ÷ 8 exact, a în 88..800.
    Greu: două familii, pe rând (i % 2): câtul și restul la a ÷ 4, cu a de 3 cifre care nu se
          împarte exact (restul 1, 2 sau 3; fără virgulă, zecimalele vin în Y, decizia lui
          Cristian, 22 septembrie 2026); a ÷ 8 exact, a de 4 cifre.
    Oral: a ÷ 4 exact, a în 44..148.
    Răspunsul: câtul, calculat exact.
    """
    def ex(a, d):
        return {"enunt": f"{a} ÷ {d}", "raspuns": _zecimal(Fraction(a, d))}
    if nivel == "usor":
        return ex(4 * rng.randint(11, 49), 4)
    if nivel == "oral":
        return ex(4 * rng.randint(11, 37), 4)
    if nivel == "mediu":
        return ex(8 * rng.randint(11, 100), 8)
    if i % 2 == 0:
        while True:
            a = rng.randint(101, 999)
            if a % 4:
                return {"enunt": f"Câtul și restul: {a} ÷ 4", "raspuns": f"{a // 4} rest {a % 4}"}
    return ex(8 * rng.randint(125, 1249), 8)
