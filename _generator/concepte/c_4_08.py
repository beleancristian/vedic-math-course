"""4.08 - Suma cifrelor unui pătrat și ultima lui cifră: două teste care pot spune „nu e pătrat", niciodată „sigur e"."""
import math

from nucleu import _radacina, concept

ULTIMA_REA = (2, 3, 7, 8)
SUMA_BUNA = (1, 4, 7, 9)
# Ordinea da / nu într-un bloc de 10: cinci de fiecare, amestecate, fără alternanță regulată.
# Fiecare nivel pornește din alt loc, ca blocurile de pe aceeași fișă să nu aibă aceeași ordine.
ORDINE_DA = (0, 1, 1, 0, 1, 0, 0, 1, 0, 1)
PORNIRE = {"usor": 0, "mediu": 3, "greu": 6}


def _e_patrat(n):
    return math.isqrt(n) ** 2 == n


@concept("4.08")
def ex_4_08(nivel, rng, i=0):
    """Poate fi un număr pătrat perfect? Testul ultimei cifre și testul sumei cifrelor.

    La ușor, mediu și greu, din fiecare 10 exerciții 5 au răspunsul „da" și 5 „nu", într-o ordine
    amestecată fixă (ORDINE_DA), pornită din alt loc la fiecare nivel.
    Ușor: „Poate fi N pătrat perfect? Uită-te la ultima cifră.", N în 100..9999. Cei cu „nu" se termină
          în 2, 3, 7 sau 8; cei cu „da, poate" sunt fie pătrate adevărate (o treime, 10² .. 99²),
          fie numere oarecare terminate în 1, 4, 6 sau 9.
    Mediu: N în 1000..99999 terminat în 1, 4, 6 sau 9 (ultima cifră trece), deci decide suma cifrelor:
           „nu" când suma redusă e 2, 3, 5, 6 sau 8; „da, poate" când e 1, 4, 7 sau 9.
    Greu: N de patru cifre care trece ambele teste (suma cifrelor 1, 4, 7, 9; ultima cifră bună):
          „da" = pătrat al unui număr din 32..99, fără cele terminate în 0; „nu" = număr la cel mult 60
          de un pătrat, terminat în 1, 4, 6 sau 9, care nu e pătrat. Copilul decide cu pătratele vecine.
    Oral: „Ultima cifră a lui n²", n în 11..99, fără cele terminate în 0.
    Se exclude: la toate nivelurile, numerele care nu sunt pătrate și se termină în 0 sau 5
    (acolo testul are o regulă în plus, discutată doar în fișă).
    Răspunsul: „da, poate" / „nu", cu testul; la greu „da" / „nu" cu pătratele vecine (verificat cu math.isqrt).
    """
    if nivel == "oral":
        n = rng.randint(11, 99)
        while n % 10 == 0:
            n = rng.randint(11, 99)
        return {"enunt": f"Ultima cifră a lui {n}²", "raspuns": str(n * n % 10)}
    vreau_da = ORDINE_DA[(i + PORNIRE[nivel]) % 10] == 1
    if nivel == "usor":
        if not vreau_da:
            n = rng.randint(10, 999) * 10 + rng.choice(ULTIMA_REA)
            return {"enunt": f"Poate fi {n} pătrat perfect? Uită-te la ultima cifră.",
                    "raspuns": f"nu (se termină în {n % 10})"}
        if rng.random() < 0.33:
            n = rng.randint(10, 99) ** 2
        else:
            n = rng.randint(10, 999) * 10 + rng.choice((1, 4, 6, 9))
        return {"enunt": f"Poate fi {n} pătrat perfect? Uită-te la ultima cifră.",
                "raspuns": f"da, poate (se termină în {n % 10})"}
    if nivel == "mediu":
        while True:
            n = rng.randint(100, 9999) * 10 + rng.choice((1, 4, 6, 9))
            s = _radacina(n)
            if (s in SUMA_BUNA) == vreau_da:
                break
        enunt = f"Ultima cifră e bună. Poate fi {n} pătrat perfect? Uită-te la suma cifrelor."
        if vreau_da:
            return {"enunt": enunt, "raspuns": f"da, poate (suma cifrelor dă {s})"}
        return {"enunt": enunt, "raspuns": f"nu (suma cifrelor dă {s})"}
    enunt = "{n} trece ambele teste. E pătrat perfect sau nu?"
    if vreau_da:
        r = rng.randint(32, 99)
        while r % 10 == 0:
            r = rng.randint(32, 99)
        return {"enunt": enunt.format(n=r * r), "raspuns": f"da ({r}² = {r * r})"}
    while True:
        r = rng.randint(32, 98)
        n = r * r + rng.randint(-60, 60)
        if (1000 <= n <= 9999 and not _e_patrat(n) and n % 10 in (1, 4, 6, 9)
                and _radacina(n) in SUMA_BUNA):
            break
    k = math.isqrt(n)
    return {"enunt": enunt.format(n=n),
            "raspuns": f"nu (e între {k}² = {k * k} și {k + 1}² = {(k + 1) ** 2})"}
