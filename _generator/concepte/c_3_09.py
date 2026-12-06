"""3.09 - Divizibilitatea prin osculație: se împarte exact sau nu, fără să împarți, cu osculatorul (Ekādhika)."""
from nucleu import concept

# Ce răspunsuri sunt „da" în fiecare bloc de 10, după poziție: jumătate da, jumătate nu, fără alternanța da-nu-da-nu,
# ca să nu învețe copilul un tipar în loc de metodă.
TIPAR = (1, 0, 0, 1, 0, 1, 1, 0, 1, 0)


def osculator(d):
    """Osculatorul pozitiv (Ekādhika) al lui d: cel mai mic p cu 10·p − 1 multiplu de d (19 -> 2, 7 -> 5, 13 -> 4).

    Numerele pare și cele terminate în 5 nu au osculator (niciun multiplu al lor nu se termină în 9).
    """
    if d % 2 == 0 or d % 5 == 0:
        raise ValueError(f"{d} nu are osculator: e par sau se termină în 0 sau 5")
    p = 1
    while (10 * p - 1) % d:
        p += 1
    return p


def lant(n, p):
    """Șirul de osculații: tai ultima cifră și o aduni, înmulțită cu p, la ce rămâne; te oprești sub 100."""
    pasi = [n]
    while n >= 100:
        n = n // 10 + p * (n % 10)
        pasi.append(n)
    return pasi


def _numar(rng, d, da, lo, hi):
    """Un număr în [lo, hi], fără 0 final, multiplu de d dacă ``da``, altfel nu."""
    while True:
        if da:
            n = d * rng.randint(-(-lo // d), hi // d)
        else:
            n = rng.randint(lo, hi)
        if n % 10 and (n % d == 0) == da:
            return n


# Pentru oral: osculatorii de știut (terminați în 9) și cei calculați dintr-un multiplu terminat în 9.
_ORAL = (9, 19, 29, 39, 49, 59, 69, 79, 89, 99, 3, 7, 13, 17, 23, 43)


@concept("3.09")
def ex_3_09(nivel, rng, i=0):
    """Rețeta (identică cu secțiunea 12 a fișei):

    Ușor: „Se împarte N exact la 19? (cheia 2)", N în 100..9999, fără 0 final.
    Mediu: la fel, cu împărțitorul pe rând 7, 13, 29 (osculatorii 5, 4, 3, dați în enunț), N în 100..9999.
    Greu: împărțitorul pe rând 23, 39, 49, fără osculator în enunț; N în 1000..99999, fără 0 final.
    La toate trei: în fiecare bloc de 10, jumătate „da" (N multiplu) și jumătate „nu", după TIPAR.
    Răspuns: „da: 2774 → 285 → 38" / „nu: 1464 → 154 → 23"; te oprești sub 100 și verifici cu tabla împărțitorului.
    Oral: „Care e cheia lui d?", d din 9, 19, ..., 99 și 3, 7, 13, 17, 23, 43.
    """
    if nivel == "oral":
        d = rng.choice(_ORAL)
        p = osculator(d)
        if d % 10 == 9:
            return {"enunt": f"Care e cheia lui {d}?", "raspuns": str(p)}
        return {"enunt": f"Care e cheia lui {d}?",
                "raspuns": f"{p} ({d} × {(10 * p - 1) // d} face {10 * p - 1})"}
    da = bool(TIPAR[i % 10])
    if nivel == "usor":
        d, lo, hi = 19, 100, 9999
    elif nivel == "mediu":
        d, lo, hi = (7, 13, 29)[i % 3], 100, 9999
    else:
        d, lo, hi = (23, 39, 49)[i % 3], 1000, 99999
    p = osculator(d)
    n = _numar(rng, d, da, lo, hi)
    pasi = lant(n, p)
    enunt = f"Se împarte {n} exact la {d}?"
    if nivel != "greu":
        enunt += f" (cheia {p})"
    raspuns = ("da: " if da else "nu: ") + " → ".join(str(x) for x in pasi)
    return {"enunt": enunt, "raspuns": raspuns}
