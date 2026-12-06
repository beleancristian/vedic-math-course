"""4.04 - Fracțiile auxiliare: numitori terminați în 9 (tipul 1), în 1 (tipul 2) și în 3 sau 7 aduși la 9."""
from math import gcd

from nucleu import concept


def auxiliara(k, d):
    """Fracția auxiliară a lui k/d, cu d terminat în 9 sau în 1, ca text: 7/39 -> "0,7/4"; 36/61 -> "3,5/6".

    Tipul 1 (d terminat în 9): numărătorul rămâne, numitorul devine Ekādhika (d + 1) / 10.
    Tipul 2 (d terminat în 1): numărătorul scade cu 1, numitorul devine (d − 1) / 10.
    Numărătorul se scrie mutat cu o poziție după virgulă (Tirthaji scrie .7/4 pentru 7/39).
    """
    if d % 10 == 9:
        n, e = k, (d + 1) // 10
    else:
        n, e = k - 1, (d - 1) // 10
    return f"{n // 10},{n % 10}/{e}"


def zecimale_auxiliare(k, d, n):
    """Primele n zecimale ale lui k/d prin fracția auxiliară (d terminat în 9 sau în 1).

    Tipul 1: împarți numărătorul la Ekādhika; următorul deîmpărțit = restul lipit în fața cifrei obținute.
    Tipul 2: împarți (numărătorul − 1) la (d − 1)/10; următorul deîmpărțit = restul lipit în fața complementului
    din 9 al cifrei obținute.
    """
    tip1 = d % 10 == 9
    e = (d + 1) // 10 if tip1 else (d - 1) // 10
    deimpartit = k if tip1 else k - 1
    cifre = []
    for _ in range(n):
        c, r = divmod(deimpartit, e)
        cifre.append(str(c))
        deimpartit = 10 * r + (c if tip1 else 9 - c)
    return "".join(cifre)


def _numarator(rng, d):
    """Un numărător k în 1..d−1, prim cu d."""
    k = rng.randint(1, d - 1)
    while gcd(k, d) != 1:
        k = rng.randint(1, d - 1)
    return k


INMULTITOR = {7: 7, 13: 3, 23: 3}  # 7 × 7 = 49; 13 × 3 = 39; 23 × 3 = 69


@concept("4.04")
def ex_4_04(nivel, rng, i=0):
    """Fracțiile auxiliare.

    Ușor: tipul 1, k/d cu d în {39, 49, 59} (Ekādhika 4, 5, 6), k prim cu d; primele 4 zecimale.
    Mediu: pe rând (i % 2): tipul 1 cu d în {69, 79, 89} (Ekādhika 7, 8, 9); tipul 2 cu d în {21, 31, 41, 51}
           (împarți la 2, 3, 4, 5 și lucrezi cu complementul din 9); primele 4 zecimale.
    Greu: numitor terminat în 3 sau 7, adus întâi la 9: k/7 = 7k/49, k/13 = 3k/39, k/23 = 3k/69; primele 6 zecimale.
    Oral: pe rând (i % 2): Ekādhika lui d (d în 19, 29, ..., 189, fără 99); cu cât înmulțești d, terminat în 3 sau 7,
          ca să se termine în 9 (3, respectiv 7).
    Răspunsul: cifrele cerute, apoi fracția auxiliară folosită (sau numărul cerut, la orale).
    """
    if nivel == "oral":
        if i % 2 == 0:
            d = rng.choice([x for x in range(19, 190, 10) if x != 99])
            return {"enunt": f"Ekādhika lui {d}", "raspuns": str((d + 1) // 10)}
        d = rng.choice([x for x in range(3, 98) if x % 10 in (3, 7)])
        m = 3 if d % 10 == 3 else 7
        return {"enunt": f"Cu cât înmulțești {d} ca să se termine în 9?", "raspuns": f"{m} ({d} × {m} = {d * m})"}
    if nivel == "greu":
        d = rng.choice((7, 13, 13, 23, 23))
        k = _numarator(rng, d)
        m = INMULTITOR[d]
        z = zecimale_auxiliare(m * k, m * d, 6)
        return {"enunt": f"Primele 6 zecimale ale lui {k}/{d}, cu o fracție ajutătoare",
                "raspuns": f"{z} (întâi {m * k}/{m * d}, apoi {auxiliara(m * k, m * d)})"}
    if nivel == "usor":
        d = rng.choice((39, 49, 59))
    elif i % 2 == 0:
        d = rng.choice((69, 79, 89))
    else:
        d = rng.choice((21, 31, 41, 51))
    k = _numarator(rng, d)
    return {"enunt": f"Primele 4 zecimale ale lui {k}/{d}, cu fracția ajutătoare",
            "raspuns": f"{zecimale_auxiliare(k, d, 4)} (fracția ajutătoare {auxiliara(k, d)})"}
