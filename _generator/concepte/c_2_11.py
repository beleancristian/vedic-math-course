"""2.11 - Înmulțirea de la stânga la dreapta: drumul din 2.09, făcut repede, cu prima cifră a rezultatului spusă întâi."""
from nucleu import concept


def se_potriveste_2_06(x, y):
    """Adevărat dacă x × y (2 cifre fiecare) are tiparul lui 2.06: zeci egale și unități cu suma 10, sau oglinda."""
    a, b, c, d = x // 10, x % 10, y // 10, y % 10
    return (a == c and b + d == 10) or (b == d and a + c == 10)


def a_doua_privire(x, y):
    """Adevărat dacă la x × y (2 cifre fiecare) prima parte se schimbă după bucata din dreapta:
    unitățile crucii plus zecile bucății din dreapta trec de 9 (38 × 29: crucea 43, dreapta 72, 3 + 7 = 10)."""
    a, b, c, d = x // 10, x % 10, y // 10, y % 10
    return (a * d + b * c) % 10 + (b * d) // 10 >= 10


@concept("2.11")
def ex_2_11(nivel, rng, i=0):
    """Înmulțirea de la stânga la dreapta, exercițiul de viteză: copilul spune (sau scrie fără să șteargă)
    rezultatul începând cu prima cifră, după regula privirii înainte.

    Ușor: ab × c, ab în 12..99 fără 0 final, c în 3..9, cu b·c cel puțin 10 (zecile trec la stânga).
    Mediu: ab × cd fără niciun transport (crucea și dreapta cel mult 9; stânga poate avea două cifre),
           cifre 1..9, fără 11: se spune bucată cu bucată, fără privire înainte.
    Greu: ab × cd, cifre 1..9, cu transport; pe rând (i % 2): o privire ajunge (unitățile crucii plus zecile
          din dreapta rămân sub 10) și a doua privire trebuie (trec de 9). Fără 11, fără perechile pentru
          2.06 și fără ambii factori în 91..99 (2.05).
    Oral: ab × c, ab în 12..59 fără 0 final, c în 3..9, cu b·c cel puțin 10.
    Nicăieri factorii 25 și 75 (2.01, 2.15); la greu nici 99 (2.03).
    """
    def ex(x, y):
        return {"enunt": f"{x} × {y}", "raspuns": str(x * y)}
    if nivel in ("usor", "oral"):
        hi = 99 if nivel == "usor" else 59
        while True:
            ab, c = rng.randint(12, hi), rng.randint(3, 9)
            if ab % 10 and ab not in (25, 75) and (ab % 10) * c >= 10:
                return ex(ab, c)
    while True:
        a, b, c, d = (rng.randint(1, 9) for _ in range(4))
        x, y = 10 * a + b, 10 * c + d
        if 11 in (x, y) or 25 in (x, y) or 75 in (x, y):
            continue
        cruce, dreapta = a * d + b * c, b * d
        if nivel == "mediu":
            if cruce <= 9 and dreapta <= 9:
                return ex(x, y)
            continue
        if cruce <= 9 and dreapta <= 9:
            continue
        if se_potriveste_2_06(x, y) or (x >= 91 and y >= 91) or 99 in (x, y):
            continue
        if a_doua_privire(x, y) == (i % 2 == 1):
            return ex(x, y)
