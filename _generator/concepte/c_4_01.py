"""4.01 - Numerele cu bară: o cifră poate fi negativă (3 2̄ înseamnă 30 − 2 = 28)."""
from nucleu import concept

BARA = "\u0304"


def scrie_cu_bare(cifre):
    """Lista de cifre cu semn -> text: [3, -2] -> "3 2̄"; [20, -8] -> "20 8̄". Zero rămâne 0."""
    return " ".join(f"{-c}{BARA}" if c < 0 else str(c) for c in cifre)


def valoare(cifre):
    """Valoarea unui număr cu bare: [3, -3, -4, -7] -> 3000 − 300 − 40 − 7 = 2653."""
    v = 0
    for c in cifre:
        v = v * 10 + c
    return v


def fara_cifre_mari(n):
    """Scrie ``n`` fără cifrele 6, 7, 8, 9, de la dreapta la stânga: cifra mare devine cifra − 10 cu bară
    și dă 1 în plus cifrei din stânga (287 -> 3 1̄ 3̄; 3888 -> 4 1̄ 1̄ 2̄; 4884 -> 5 1̄ 2̄ 4)."""
    cifre = [int(c) for c in str(n)][::-1]
    out, plus = [], 0
    for c in cifre:
        c += plus
        if c >= 6:
            out.append(c - 10)
            plus = 1
        else:
            out.append(c)
            plus = 0
    if plus:
        out.append(plus)
    return out[::-1]


def grupuri_curate(n):
    """Numărul are cel puțin două cifre mari (6..9), prima cifră cel mult 4, iar fiecare grup de cifre mari
    are în stânga o cifră de cel mult 4. Așa merge regula de la stânga la dreapta dintr-o singură trecere:
    cifra dinaintea grupului crește cu 1 (și rămâne mică), grupul se ia „toate din 9 și ultimul din 10"."""
    s = str(n)
    if int(s[0]) > 4 or sum(c >= "6" for c in s) < 2:
        return False
    return all(s[k - 1] <= "4" for k in range(1, len(s)) if s[k] >= "6" and s[k - 1] < "6")


def pe_coloane(a, b):
    """a − b cifră cu cifră, fără împrumut: 623 − 188 -> [5, -6, -5]."""
    sa, sb = str(a), str(b).zfill(len(str(a)))
    return [int(x) - int(y) for x, y in zip(sa, sb)]


@concept("4.01")
def ex_4_01(nivel, rng, i=0):
    """Numerele cu bară.

    Ușor, pe rând (i % 2): „Scrie cu bară: 28" (a în 16..89 cu unitățile 6..9) -> "3 2̄";
          „Ce număr e 3 2̄?" (zecile 2..9, cifra cu bară 1..4) -> 28.
    Mediu: abc − def pe coloane, fără împrumut (abc > def, a > d, cel puțin o coloană negativă)
           -> forma cu bare și numărul normal: "5 6̄ 5̄, adică 435".
    Greu, trei familii pe rând (i % 3):
          scădere de 4 cifre pe coloane, cu cel puțin două coloane negative; la jumătate din ele
          deîmpărțitul e o mie rotundă (5000 − 2347 -> 3 3̄ 4̄ 7̄, adică 2653);
          „Scrie fără cifre mari": 3-4 cifre, prima cifră 1..4, cel puțin două cifre mari (6..9), fiecare grup
          de cifre mari cu o cifră de cel mult 4 în stânga -> 4 1̄ 1̄ 2̄;
          „Ce număr e 5 2̄ 3̄ 1?": 4 cifre, prima 2..9, celelalte 1..5, exact două cu bară -> numărul normal.
    Oral: „Ce număr e 4 1̄?" (zecile 2..9, cifra cu bară 1..5).
    """
    if nivel == "oral" or (nivel == "usor" and i % 2 == 1):
        hi = 5 if nivel == "oral" else 4
        cifre = [rng.randint(2, 9), -rng.randint(1, hi)]
        return {"enunt": f"Ce număr e {scrie_cu_bare(cifre)}?", "raspuns": str(valoare(cifre))}
    if nivel == "usor":
        a = rng.randint(1, 8) * 10 + rng.randint(6, 9)
        return {"enunt": f"Scrie cu bară: {a}", "raspuns": scrie_cu_bare([a // 10 + 1, a % 10 - 10])}
    if nivel == "mediu":
        while True:
            a, b = rng.randint(200, 999), rng.randint(100, 899)
            col = pe_coloane(a, b)
            if col[0] > 0 and any(c < 0 for c in col[1:]):
                return _scadere(a, b)
    familie = i % 3
    if familie == 0:
        while True:
            a = rng.randint(2, 9) * 1000 if (i // 3) % 2 == 0 else rng.randint(2000, 9999)
            b = rng.randint(1000, a - 1)
            col = pe_coloane(a, b)
            if col[0] > 0 and sum(c < 0 for c in col[1:]) >= 2 and b % 10:
                return _scadere(a, b)
    if familie == 1:
        while True:
            n = rng.randint(100, 4999)
            if grupuri_curate(n):
                return {"enunt": f"Scrie fără cifre mari (6, 7, 8, 9): {n}", "raspuns": scrie_cu_bare(fara_cifre_mari(n))}
    while True:
        cifre = [rng.randint(2, 9)] + [rng.randint(1, 5) for _ in range(3)]
        poz = rng.sample([1, 2, 3], 2)
        for p in poz:
            cifre[p] = -cifre[p]
        return {"enunt": f"Ce număr e {scrie_cu_bare(cifre)}?", "raspuns": str(valoare(cifre))}


def _scadere(a, b):
    col = pe_coloane(a, b)
    return {"enunt": f"Scade pe coloane, fără împrumut: {a} − {b}",
            "raspuns": f"{scrie_cu_bare(col)}, adică {a - b}"}
