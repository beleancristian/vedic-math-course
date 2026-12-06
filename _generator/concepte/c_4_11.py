"""4.11 - Rădăcina pătrată generală (Vargamūla): împărțitorul e dublul rădăcinii găsite."""
import math

from nucleu import _fara_zero_final, concept


def _radical(r):
    return {"enunt": f"√{r * r}", "raspuns": str(r)}


def _nu_e_patrat(rng, lo, hi):
    n = rng.randint(lo, hi)
    while math.isqrt(n) ** 2 == n:
        n = rng.randint(lo, hi)
    return n


@concept("4.11")
def ex_4_11(nivel, rng, i=0):
    """Rădăcina pătrată prin metoda generală (prima parte, împărțitorul dublu, verificarea cu restul).

    Ușor: √(r²), r în 32..99, fără 0 final (pătrate de 4 cifre; prima parte e primul grup de două cifre).
    Mediu: √(r²), r în 101..316, fără 0 final (pătrate de 5 cifre; prima parte are trei cifre,
           rădăcina ei are două, deci împărțitorul are două cifre).
    Greu: √N cu o zecimală, rotunjit în jos, N în 1000..9999 care nu e pătrat perfect,
          fără cazurile în care zecimala iese 0. Enunțul e scris cu cuvinte, ca să nu fie comparat
          cu valoarea exactă.
    Oral: pe rând (i % 2): prima cifră a rădăcinii lui N; împărțitorul metodei (dublul primei cifre),
          N în 1000..9999.
    Răspunsul: rădăcina; la greu, partea întreagă, virgulă, prima zecimală (rotunjit în jos).
    """
    if nivel == "usor":
        return _radical(_fara_zero_final(rng, 32, 99))
    if nivel == "mediu":
        return _radical(_fara_zero_final(rng, 101, 316))
    if nivel == "greu":
        while True:
            n = _nu_e_patrat(rng, 1000, 9999)
            zecimi = math.isqrt(100 * n)  # rădăcina, în zecimi, rotunjită în jos
            if zecimi % 10:
                return {"enunt": f"√{n} cu o zecimală, rotunjit în jos",
                        "raspuns": f"{zecimi // 10},{zecimi % 10}"}
    n = rng.randint(1000, 9999)
    a = math.isqrt(n // 100)
    if i % 2 == 0:
        return {"enunt": f"Prima cifră a rădăcinii pătrate a lui {n}", "raspuns": str(a)}
    return {"enunt": f"Rădăcina lui {n} prin metoda generală: la ce număr împarți?", "raspuns": str(2 * a)}
