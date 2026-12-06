"""3.03 - Împărțirea la 9: câtul din sumele parțiale ale cifrelor, restul din suma tuturor."""
from nucleu import concept


def _cifre(n):
    return [int(x) for x in str(n)]


def _sume_partiale(n):
    """Sumele parțiale ale cifrelor, de la stânga: 2301 -> [2, 5, 5, 6]. Ultima e restul brut."""
    s, out = 0, []
    for c in _cifre(n):
        s += c
        out.append(s)
    return out


def _ex(n):
    q, r = divmod(n, 9)
    return {"enunt": f"Câtul și restul: {n} ÷ 9", "raspuns": f"{q} rest {r}"}


@concept("3.03")
def ex_3_03(nivel, rng, i=0):
    """Împărțirea la 9 prin sume parțiale (Nikhilam, complementul 1).

    Ușor: ab ÷ 9 cu a + b ≤ 8 (câtul e prima cifră, restul e suma cifrelor, fără corectare);
          numerele terminate în 0 apar rar (cam unul din cinci).
    Mediu: pe rând (i % 2), abc ÷ 9 și abcd ÷ 9, cu toate sumele parțiale ≤ 8 (fără transport, fără corectare)
           și cel mult un 0 (altfel ies prea multe numere ca 2000 sau 3004).
    Greu: abcd ÷ 9, pe rând (i % 2):
          restul trece: sumele parțiale din cât ≤ 9, suma tuturor cifrelor ≥ 9 (restul brut se corectează);
          transport în cât: o sumă parțială din cât ≥ 10, suma tuturor cifrelor ≤ 26.
    Oral: ab ÷ 9, ab în 10..89.
    Răspunsul: câtul și restul adevărate, „q rest r" (restul între 0 și 8).
    """
    if nivel == "usor":
        a = rng.randint(1, 8)
        jos = 1 if a < 8 and rng.random() < 0.8 else 0  # numerele rotunde (50, 70) doar din când în când
        return _ex(10 * a + rng.randint(jos, 8 - a))
    if nivel == "oral":
        return _ex(rng.randint(10, 89))
    if nivel == "mediu":
        lo, hi = (100, 999) if i % 2 == 0 else (1000, 9999)
        while True:
            n = rng.randint(lo, hi)
            if _sume_partiale(n)[-1] <= 8 and str(n).count("0") <= 1:
                return _ex(n)
    while True:
        n = rng.randint(1000, 9999)
        s = _sume_partiale(n)
        if i % 2 == 0 and max(s[:-1]) <= 9 and s[-1] >= 9:
            return _ex(n)
        if i % 2 == 1 and max(s[:-1]) >= 10 and s[-1] <= 26:
            return _ex(n)
