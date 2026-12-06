"""3.05 - Divizor sub bază, cât de două cifre: complementul divizorului, produsele scrise sub coloanele următoare."""
from nucleu import concept

DIVIZORI_100 = (88, 89, 91, 92, 93, 94, 95, 96, 97)
DIVIZORI_1000 = tuple(d for d in range(881, 900) if d % 10)


def coloane(n, d, k):
    """Așezarea din fișă, calculată pe coloane.

    Baza e 10**k, complementul c = baza − d. Ultimele k cifre ale lui n sunt zona restului.
    Pentru fiecare coloană a câtului, de la stânga: suma coloanei e cifra câtului (poate avea două cifre);
    produsul ei cu c se scrie sub următoarele k coloane, ca număr de k cifre (cu 0 în față dacă e scurt;
    dacă e mai lung, ce e în plus rămâne în prima dintre ele).
    Întoarce (sumele din zona câtului, sumele din zona restului, produsele scrise).
    Invariantul: n = cât_brut × d + rest_brut, unde cât_brut și rest_brut se citesc „ce am, ori 10, plus".
    """
    c = 10 ** k - d
    col = [int(x) for x in str(n)]
    m = len(col) - k
    cat, produse = [], []
    for j in range(m):
        s = col[j]
        cat.append(s)
        p = s * c
        produse.append(p)
        for t in range(k - 1):
            col[j + k - t] += (p // 10 ** t) % 10
        col[j + 1] += p // 10 ** (k - 1)
    return cat, col[m:], produse


def _valoare(parti):
    v = 0
    for x in parti:
        v = v * 10 + x
    return v


def _ex(n, d):
    q, r = divmod(n, d)
    return {"enunt": f"Câtul și restul: {n} ÷ {d}", "raspuns": f"{q} rest {r}"}


@concept("3.05")
def ex_3_05(nivel, rng, i=0):
    """Divizor puțin sub 100 (sau sub 1000), cât de două cifre.

    Ușor: abcd ÷ d, d în 88, 89, 91..97: fără transport (fiecare coloană dă o singură cifră,
          fiecare produs are cel mult două cifre) și restul brut sub divizor; câtul are două cifre.
    Mediu: la fel, dar cu transport: o coloană trece de 9 sau restul brut ajunge la divizor
           (restul brut sub dublul divizorului, deci cel mult o corectare); câtul final are două cifre.
    Greu: abcde ÷ d, d în 881..899 fără 0 final (complementul 101..119), a în 1..3,
          cifra a doua a câtului cel mult 9, restul brut sub dublul divizorului; câtul final are două cifre.
    Oral: pe rând (i % 2): cât îi lipsește lui d până la 100 (d în 81..98, fără 90);
          abc ÷ d, d în 88, 89, 91..97, a în 1..3, fără corectare (câtul e a, restul bc + a × complementul).
    Răspunsul: câtul și restul adevărate, „q rest r" (la complement, numărul).
    """
    if nivel == "oral":
        if i % 2 == 0:
            d = rng.choice([x for x in range(81, 99) if x != 90])
            return {"enunt": f"Cât îi lipsește lui {d} până la 100?", "raspuns": str(100 - d)}
        while True:
            d, n = rng.choice(DIVIZORI_100), rng.randint(100, 399)
            if n % 100 + (n // 100) * (100 - d) < d:
                return _ex(n, d)
    if nivel == "greu":
        while True:
            d, n = rng.choice(DIVIZORI_1000), rng.randint(10000, 39999)
            cat, rest, _ = coloane(n, d, 3)
            if cat[1] <= 9 and _valoare(rest) < 2 * d and 10 <= n // d <= 99:
                return _ex(n, d)
    while True:
        d, n = rng.choice(DIVIZORI_100), rng.randint(1000, 9999)
        cat, rest, produse = coloane(n, d, 2)
        if max(produse) >= 100 or not 10 <= n // d <= 99:
            continue
        curat = max(cat + rest) <= 9 and _valoare(rest) < d
        if nivel == "usor" and curat:
            return _ex(n, d)
        if nivel == "mediu" and not curat and _valoare(rest) < 2 * d:
            return _ex(n, d)
