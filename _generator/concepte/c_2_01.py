"""2.01 - Înmulțirea cu 4, 8, 5, 25, 50: dublări, înjumătățiri și mutarea pe tije, în loc de înmulțire."""
from nucleu import concept, _fara_zero_final


def _par_fara_zero_final(rng, lo, hi):
    """Un număr par în [lo, hi] care nu se termină în 0."""
    while True:
        a = rng.randint(lo, hi)
        if a % 2 == 0 and a % 10:
            return a


def _impar(rng, lo, hi):
    """Un număr impar în [lo, hi]."""
    while True:
        a = rng.randint(lo, hi)
        if a % 2:
            return a


@concept("2.01")
def ex_2_01(nivel, rng, i=0):
    """Proporțional: ×4 = dublu de dublu; ×8 = trei dublări; ×5 = ×10 și jumătate; ×50 = ×100 și jumătate;
    ×25 = ×100 și jumătate din jumătate.

    Ușor: a × 5, a în 12..98, fără 0 final.
    Mediu: pe rând (i % 2): a × 25 cu a par în 12..96, fără 0 final; a × 50 cu a în 12..98, fără 0 final.
    Greu: trei familii, pe rând (i % 3): a × 4 cu a în 101..999, fără 0 final; a × 8 cu a în 101..999,
          fără 0 final; a × 25 cu a impar în 13..99.
    Oral: a × 5, a în 11..29, fără 0 final.
    """
    def ex(a, m):
        return {"enunt": f"{a} × {m}", "raspuns": str(a * m)}
    if nivel == "usor":
        return ex(_fara_zero_final(rng, 12, 98), 5)
    if nivel == "oral":
        return ex(_fara_zero_final(rng, 11, 29), 5)
    if nivel == "mediu":
        if i % 2 == 0:
            return ex(_par_fara_zero_final(rng, 12, 96), 25)
        return ex(_fara_zero_final(rng, 12, 98), 50)
    familie = i % 3
    if familie == 0:
        return ex(_fara_zero_final(rng, 101, 999), 4)
    if familie == 1:
        return ex(_fara_zero_final(rng, 101, 999), 8)
    return ex(_impar(rng, 13, 99), 25)
