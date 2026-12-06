"""4.03 - Zecimalele periodice: familiile 9, 11, 99 prin observare, ciclul lui 7 și 1/19, 1/29 prin Ekādhika."""
from nucleu import concept


def perioada(k, d):
    """k/d scris ca text cu perioada în paranteză (împărțire lungă), de exemplu 23/7 -> "3,(285714)".

    Merge și pentru zecimale mixte (1/6 -> "0,1(6)") și exacte (1/4 -> "0,25"), deși aici apar doar periodice simple.
    """
    q, r = divmod(k, d)
    vazute, cifre = {}, []
    while r and r not in vazute:
        vazute[r] = len(cifre)
        r *= 10
        cifre.append(str(r // d))
        r %= d
    if not r:
        return f"{q},{''.join(cifre)}" if cifre else str(q)
    s = vazute[r]
    return f"{q},{''.join(cifre[:s])}({''.join(cifre[s:])})"


def ekadhika_de_la_stanga(k, d, n):
    """Primele n zecimale ale lui k/d (d terminat în 9) prin împărțirea la Ekādhika, de la stânga.

    Ekādhika e = (d + 1) / 10. Primul deîmpărțit e numărătorul; la fiecare pas cifra câtului e următoarea zecimală,
    iar următorul deîmpărțit e restul lipit în fața acelei cifre (rest × 10 + cifră).
    """
    e = (d + 1) // 10
    cifre, deimpartit = [], k
    for _ in range(n):
        c, r = divmod(deimpartit, e)
        cifre.append(str(c))
        deimpartit = 10 * r + c
    return "".join(cifre)


@concept("4.03")
def ex_4_03(nivel, rng, i=0):
    """Zecimalele periodice.

    Ușor: pe rând (i % 2): numitor 9, 3 sau 11 (k/9 cu k în 1..8, k/3 cu k în 1..2, k/11 cu k în 1..10);
          numitor 99 (k în 1..98, fără multiplii lui 11, ca perioada să fie chiar de două cifre).
    Mediu: k/7 cu k în 1..48, fără multiplii lui 7; cam 4 din 10 cu k în 1..6 (ciclul rotit, fără întregi),
           restul cu întregi (23/7: 3 întregi și 2/7).
    Greu: pe rând (i % 2): primele 6 zecimale ale lui k/19 (k în 1..18) și ale lui k/29 (k în 1..28, fără 0),
          prin împărțirea la Ekādhika (2, respectiv 3), de la stânga.
    Oral: k/9 cu k în 1..35, fără multiplii lui 9; cam jumătate cu k în 1..8.
    Răspunsul: zecimala cu perioada în paranteză (0,(142857)); la greu, exact cele 6 cifre cerute.
    """
    if nivel == "usor":
        if i % 2 == 0:
            d = rng.choice((9, 9, 9, 3, 11, 11, 11))
            k = rng.randint(1, d - 1)
        else:
            d = 99
            k = rng.randint(1, 98)
            while k % 11 == 0:
                k = rng.randint(1, 98)
        return {"enunt": f"Scrie ca zecimală periodică: {k}/{d}", "raspuns": perioada(k, d)}
    if nivel == "mediu":
        k = rng.randint(1, 6) if rng.random() < 0.4 else rng.randint(8, 48)
        while k % 7 == 0:
            k = rng.randint(8, 48)
        return {"enunt": f"Scrie ca zecimală periodică: {k}/7", "raspuns": perioada(k, 7)}
    if nivel == "greu":
        d = 19 if i % 2 == 0 else 29
        k = rng.randint(1, d - 1)
        return {"enunt": f"Primele 6 zecimale ale lui {k}/{d}, împărțind la cheie ({(d + 1) // 10})",
                "raspuns": ekadhika_de_la_stanga(k, d, 6)}
    k = rng.randint(1, 8) if rng.random() < 0.5 else rng.randint(10, 35)
    while k % 9 == 0:
        k = rng.randint(10, 35)
    return {"enunt": f"Zecimala periodică pentru {k}/9", "raspuns": perioada(k, 9)}
