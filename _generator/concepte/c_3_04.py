"""3.04 - Împărțirea la 8, 7 și la 99, 98: ca la 9, dar cifra câtului se înmulțește cu complementul înainte să se adune."""
from nucleu import concept


def _ex(n, d):
    q, r = divmod(n, d)
    return {"enunt": f"Câtul și restul: {n} ÷ {d}", "raspuns": f"{q} rest {r}"}


@concept("3.04")
def ex_3_04(nivel, rng, i=0):
    """Împărțirea cu complementul, divizor puțin sub 10 sau sub 100.

    Ușor: abcd ÷ 99 (complementul 01): a + c ≤ 9, b + d ≤ 9 și nu amândouă 9, deci câtul e ab,
          restul e ab + cd, fără transport și fără corectare.
    Mediu: ÷ 8 (complementul 2), pe rând (i % 2): ab ÷ 8, ab în 10..99;
           abc ÷ 8 cu b + 2a ≤ 9 și restul brut c + 2(b + 2a) ≤ 23 (cel mult două corectări).
    Greu: pe rând (i % 2): abcd ÷ 98 (complementul 02) cu a în 1..4 și restul brut cd + 2·ab sub 196
          (cel mult o corectare); abc ÷ 7 (complementul 3) cu a în 1..3 și b + 3a ≤ 9.
    Oral: abc ÷ 99 cu a + bc ≤ 98 (câtul a, restul bc + a).
    Răspunsul: câtul și restul adevărate, „q rest r".
    """
    if nivel == "usor":
        while True:
            a, b, c, d = rng.randint(1, 9), rng.randint(0, 9), rng.randint(0, 9), rng.randint(0, 9)
            if a + c <= 9 and b + d <= 9 and not (a + c == 9 and b + d == 9):
                return _ex(1000 * a + 100 * b + 10 * c + d, 99)
    if nivel == "oral":
        while True:
            n = rng.randint(100, 999)
            if n // 100 + n % 100 <= 98:
                return _ex(n, 99)
    if nivel == "mediu":
        if i % 2 == 0:
            return _ex(rng.randint(10, 99), 8)
        while True:
            a, b, c = rng.randint(1, 9), rng.randint(0, 9), rng.randint(0, 9)
            q2 = b + 2 * a
            if q2 <= 9 and c + 2 * q2 <= 23:
                return _ex(100 * a + 10 * b + c, 8)
    if i % 2 == 0:
        while True:
            n = rng.randint(1000, 4999)
            if n % 100 + 2 * (n // 100) < 196:
                return _ex(n, 98)
    while True:
        a, b, c = rng.randint(1, 3), rng.randint(0, 9), rng.randint(0, 9)
        if b + 3 * a <= 9:
            return _ex(100 * a + 10 * b + c, 7)
