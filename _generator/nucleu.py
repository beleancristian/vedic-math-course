"""Nucleul generatorului: registrul de concepte, generarea deterministă și ajutoarele comune.

Orice modul de concept (în `generator.py` sau în `concepte/c_x_xx.py`) importă de aici
`concept` și ajutoarele de care are nevoie. `generator.py` le încarcă pe toate.
"""
import inspect
import random
import re

NIVELURI = ("usor", "mediu", "greu", "oral")
GENERATOARE = {}


def concept(cod):
    """Înregistrează funcția de exerciții pentru un cod din hartă (de exemplu "2.05")."""
    def deco(f):
        GENERATOARE[cod] = f
        return f
    return deco


def genereaza(cod, nivel, n, seed):
    """Întoarce ``n`` exerciții distincte pentru conceptul ``cod`` la nivelul ``nivel``.

    Seedul intră în rng împreună cu codul și nivelul, deci fiecare bloc are propria serie,
    iar aceeași fișă dă aceleași exerciții la fiecare rulare.
    Un produs și inversul lui (12 × 33 și 33 × 12) contează ca același exercițiu.
    """
    if cod not in GENERATOARE:
        raise KeyError(f"Nu există generator pentru conceptul {cod}")
    if nivel not in NIVELURI:
        raise ValueError(f"Nivel necunoscut: {nivel}")
    rng = random.Random(f"{cod}|{nivel}|{seed}")
    f = GENERATOARE[cod]
    primeste_index = "i" in inspect.signature(f).parameters
    vazute, out, incercari = set(), [], 0
    while len(out) < n and incercari < n * 50:
        incercari += 1
        e = f(nivel, rng, i=len(out)) if primeste_index else f(nivel, rng)
        cheie = _cheie(e["enunt"])
        if cheie in vazute:
            continue
        vazute.add(cheie)
        out.append(e)
    if len(out) < n:
        raise ValueError(f"{cod}/{nivel}: doar {len(out)} exerciții distincte din {n} cerute")
    return out


def _cheie(enunt):
    """Cheia după care se recunosc dublurile: la "a × b" ordinea factorilor nu contează."""
    m = re.fullmatch(r"(\d+) × (\d+)", enunt)
    return " × ".join(sorted(m.groups(), key=int)) if m else enunt


def _fara_zero_final(rng, lo, hi):
    """Un număr întreg în [lo, hi] care nu se termină în 0."""
    a = rng.randint(lo, hi)
    while a % 10 == 0:
        a = rng.randint(lo, hi)
    return a


def _radacina(n):
    """Suma cifrelor redusă la o cifră, cu 9 în loc de 0 (convenția fișelor): 4718 -> 2, 18 -> 9."""
    return 9 if n % 9 == 0 else n % 9
