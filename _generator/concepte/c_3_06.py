"""3.06 - Divizor peste bază (Transpune și aplică): la 112 lucrezi cu 1̄ 2̄, adică scazi de 12 ori cât ai la cât."""
from nucleu import concept
from concepte.c_4_01 import scrie_cu_bare


def transpune(n, d):
    """Împărțirea lui ``n`` la ``d`` = 10^k + s (101..125, 1001..1012) prin Transpune și aplică.

    Așezarea e cea de la 3.05, cu semnul schimbat: surplusul s se ia cu minus (112 -> 1̄ 2̄).
    Pe fiecare coloană a câtului, cifra de sus plus ce s-a scris sub ea dă cifra câtului. Cifra câtului
    ori surplusul se scrie, cu minus, pe următoarele k coloane (ce trece de k cifre rămâne în prima
    dintre ele, ca la 3.05). Ultimele k coloane dau restul.
    Întoarce (cifrele câtului, coloanele restului, câtul brut, restul brut); câtul brut × d + restul brut = n.
    """
    k = len(str(d)) - 1
    surplus = d - 10 ** k
    col = [int(c) for c in str(n)]
    lung = len(col)
    cat = []
    for j in range(lung - k):
        q = col[j]
        cat.append(q)
        semn, produs = (1 if q >= 0 else -1), abs(q) * surplus
        bucati = [produs // 10 ** (k - 1)] + [produs // 10 ** (k - 1 - m) % 10 for m in range(1, k)]
        for m, b in enumerate(bucati):
            col[j + 1 + m] -= semn * b
    rest_col = col[lung - k:]
    rest = sum(v * 10 ** (k - 1 - i) for i, v in enumerate(rest_col))
    cat_brut = sum(v * 10 ** (lung - k - 1 - i) for i, v in enumerate(cat))
    return cat, rest_col, cat_brut, rest


def curat(n, d):
    """Drumul merge fără nicio corecție: toate cifrele câtului și ale restului în 0..9, restul sub divizor."""
    cat, rest_col, _, rest = transpune(n, d)
    return all(0 <= v <= 9 for v in cat + rest_col) and 0 <= rest < d


def _ex(n, d):
    q, r = divmod(n, d)
    return {"enunt": f"Câtul și restul: {n} ÷ {d}", "raspuns": f"{q} rest {r}"}


def _alege(rng, dlo, dhi, lo, hi, bun, qmin=11, fara_final=-1):
    """Alege divizorul, apoi un deîmpărțit care trece de ``bun``, cu câtul cel puțin ``qmin``
    (și, cu ``fara_final=0``, cu câtul care nu se termină în 0)."""
    while True:
        d = rng.randint(dlo, dhi)
        if d % 10 == 0 and d % 100:
            continue
        for _ in range(300):
            n = rng.randint(lo, hi)
            if bun(n, d) and n // d >= qmin and (n // d) % 10 != fara_final:
                return _ex(n, d)


def _cu_corectie_la_rest(n, d):
    """Cifrele câtului curate, dar restul iese negativ, cu cel mult un divizor: câtul scade cu 1,
    restul crește cu divizorul."""
    cat, _, _, rest = transpune(n, d)
    return all(0 <= v <= 9 for v in cat) and -d <= rest < 0


def _greu(n, d):
    """Cel puțin o coloană negativă (cifră cu bară la cât sau la rest) sau restul în afara lui 0..d−1,
    dar cu cel mult o corecție la sfârșit (restul între −d și 2d − 1); cifrele câtului între −9 și 9."""
    cat, rest_col, _, rest = transpune(n, d)
    return (all(-9 <= v <= 9 for v in cat) and -d <= rest < 2 * d
            and (min(cat + rest_col) < 0 or not 0 <= rest < d))


@concept("3.06")
def ex_3_06(nivel, rng, i=0):
    """Divizor peste bază; răspunsul e „cât rest r".

    Ușor: abcd ÷ d, d în 101..112 (fără 110), drum curat (nicio cifră negativă, restul direct),
          câtul cel puțin 11 și fără 0 la sfârșit (altfel blocul se umple de „10 rest ...").
    La mediu și greu câtul e cel puțin 11.
    Mediu, pe rând (i % 2): 5-6 cifre ÷ d, d în 1001..1012 (fără 1010), drum curat;
          abcd ÷ d, d în 101..112, cifrele câtului curate dar restul iese negativ, între −d și −1
          (exact o corecție la sfârșit).
    Greu: 4-5 cifre ÷ d, d în 113..125 (fără 120), cu cel puțin o coloană negativă sau o corecție la rest;
          cifrele câtului între −9 și 9, cel mult o corecție la sfârșit (restul brut între −d și 2d − 1).
    Oral, pe rând (i % 2): „Cu cât e 112 peste 100 și cum îl scrii cu bare?" (d în 101..125, fără 110 și 120);
          abc ÷ d, d în 101..112, drum curat, câtul cel puțin 2.
    """
    if nivel == "usor":
        return _alege(rng, 101, 112, 1000, 9999, curat, fara_final=0)
    if nivel == "mediu":
        if i % 2 == 0:
            return _alege(rng, 1001, 1012, 10000, 999999, curat)
        return _alege(rng, 101, 112, 1000, 9999, _cu_corectie_la_rest)
    if nivel == "greu":
        return _alege(rng, 113, 125, 1000, 99999, _greu)
    if i % 2 == 0:
        while True:
            d = rng.randint(101, 125)
            if d % 10:
                break
        s = d - 100
        bare = scrie_cu_bare([-(s // 10), -(s % 10)])
        return {"enunt": f"Cu cât e {d} peste 100 și cum îl scrii cu bare?", "raspuns": f"cu {s}; {bare}"}
    return _alege(rng, 101, 112, 100, 999, curat, qmin=2)
