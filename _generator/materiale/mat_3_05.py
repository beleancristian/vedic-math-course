"""Materialele de printat pentru ghidul 3.05 - Aproape de 100, la împărțire (Divizor sub bază, cât de două cifre).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_3_05.py``.
Scrie în `Ghiduri de predare/Treapta 3/3.05 - Aproape de 100, la impartire/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, TURCOAZ,
                   dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 3"
          / "3.05 - Aproape de 100, la impartire" / "Materiale")


def calcul(n, d, k):
    """Așezarea pe coloane, ca în ghid.

    Întoarce (cifrele de sus, rândurile de produse, sumele de jos, câtul brut, restul brut).
    Un rând de produse e un dicționar {coloană: ce scrii acolo}. Produsul cifrei din coloana j
    se scrie sub coloanele j+1 .. j+k, cu 0 în față dacă e scurt; ce e în plus rămâne în prima coloană.
    """
    c = 10 ** k - d
    sus = [int(x) for x in str(n)]
    col = sus[:]
    m = len(col) - k
    randuri = []
    for j in range(m):
        s = col[j]
        p = s * c
        rand = {}
        for t in range(k - 1):
            cifra = (p // 10 ** t) % 10
            col[j + k - t] += cifra
            rand[j + k - t] = cifra
        rand[j + 1] = p // 10 ** (k - 1)
        col[j + 1] += rand[j + 1]
        randuri.append(rand)
    cat = 0
    for x in col[:m]:
        cat = cat * 10 + x
    rest = 0
    for x in col[m:]:
        rest = rest * 10 + x
    assert cat * d + rest == n, (n, d)
    return sus, randuri, col, cat, rest


def asezare(d, x0, y0, n, div, k, cw=250, rh=210, px=130, final_rest=PORTOCALIU):
    """Desenează așezarea: divizorul și complementul în stânga, deîmpărțitul sus, produsele, sumele jos."""
    sus, randuri, jos, _, _ = calcul(n, div, k)
    nc = len(sus)
    m = nc - k
    w0 = 330 if div < 100 else 400
    xs = [x0 + w0 + cw * i + cw / 2 for i in range(nc)]
    ys = [y0 + rh * r + rh / 2 for r in range(len(randuri) + 2)]
    x_bara = x0 + w0 + cw * m
    x_fin = x0 + w0 + cw * nc
    y_linie = y0 + rh * (len(randuri) + 1) + 10
    # divizorul și complementul
    comp = str(10 ** k - div).zfill(k)
    text(d, (x0 + w0 / 2 - 20, ys[0]), str(div), px, MOV, bold=True)
    text(d, (x0 + w0 / 2 - 20, ys[1]), comp, px, ROZ, bold=True)
    linie(d, (x0 + w0, y0), (x0 + w0, ys[-1] + rh / 2), MOV, 10)
    # bara pentru rest
    linie(d, (x_bara, y0), (x_bara, ys[-1] + rh / 2), MOV, 16)
    # linia de deasupra sumelor
    linie(d, (x0 + w0, y_linie), (x_fin + 30, y_linie), MOV, 10)
    for i, cifra in enumerate(sus):
        text(d, (xs[i], ys[0]), str(cifra), px, MOV, bold=True)
    for r, rand in enumerate(randuri):
        for i, cifra in rand.items():
            text(d, (xs[i], ys[r + 1]), str(cifra), px, TURCOAZ, bold=True)
    for i, s in enumerate(jos):
        col = MOV if i < m else final_rest
        text(d, (xs[i], ys[-1] + 20), str(s), px if s < 10 else int(px * 0.85), col, bold=True)
    return xs, ys, x_fin


def eticheta_rand(d, x, y, t, col=TURCOAZ):
    text(d, (x, y), t, 56, col, ancora="lm")


def pasi(d, x, y, randuri, pas=250):
    """Pașii din dreapta paginii: (eticheta mică, rândul mare, culoarea rândului mare)."""
    for mic, mare, col in randuri:
        text(d, (x, y), mic, 54, GRI, ancora="lm")
        text(d, (x, y + 90), mare, 80, col, bold=True, ancora="lm")
        y += pas


def rezultat(d, x, y, t, eticheta="rezultat:"):
    text(d, (x - 40, y), eticheta, 64, GRI, ancora="rm")
    text(d, (x, y), t, 150, MOV, bold=True, ancora="lm")


def pagina_1102():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "1102 ÷ 88 pe coloane", 120, MOV, bold=True)
    text(d, (1754, 300), "Lui 88 îi lipsesc 12 până la 100. Fiecare cifră a câtului se înmulțește cu 12.", 60, GRI)
    xs, ys, x_fin = asezare(d, 200, 520, 1102, 88, 2)
    eticheta_rand(d, x_fin + 60, ys[1], "1 × 12")
    eticheta_rand(d, x_fin + 60, ys[2], "2 × 12")
    text(d, (xs[0] + 125, ys[-1] + 190), "câtul", 56, MOV, bold=True)
    text(d, (xs[2] + 125, ys[-1] + 190), "restul", 56, PORTOCALIU, bold=True)
    rezultat(d, 700, 1980, "12 rest 46")
    text(d, (200, 2200), "Verificare: 12 × 88 + 46 = 1102", 64, MOV, ancora="lm")
    pasi(d, 2020, 520, [
        ("1. Cât îi lipsește lui 88 până la 100?", "88 → 12", ROZ),
        ("2. Prima cifră coboară în cât:", "1", MOV),
        ("3. 1 × 12 = 12, sub următoarele două:", "1 și 2", TURCOAZ),
        ("4. Aduni coloana a doua:", "1 + 1 = 2", MOV),
        ("5. 2 × 12 = 24, sub următoarele două:", "2 și 4", TURCOAZ),
        ("6. Aduni coloanele restului:", "0 + 2 + 2 = 4     2 + 4 = 6", PORTOCALIU),
    ], pas=275)
    subsol(d, 3508, 2480)
    return img


def pagina_2131():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "2131 ÷ 97: 0 în față", 120, MOV, bold=True)
    text(d, (1754, 300), "Produsul stă mereu pe două coloane: 6 se scrie 0 și 6", 60, GRI)
    xs, ys, x_fin = asezare(d, 200, 520, 2131, 97, 2)
    # cercul portocaliu în jurul lui 0
    dreptunghi(d, (xs[1] - 80, ys[1] - 95), (xs[1] + 80, ys[1] + 95), PORTOCALIU, None, 8, 40)
    eticheta_rand(d, x_fin + 60, ys[1], "2 × 03")
    eticheta_rand(d, x_fin + 60, ys[2], "1 × 03")
    rezultat(d, 700, 1980, "21 rest 94")
    text(d, (200, 2200), "Verificare: 21 × 97 + 94 = 2131", 64, MOV, ancora="lm")
    pasi(d, 2020, 520, [
        ("1. Cât îi lipsește lui 97 până la 100?", "97 → 03", ROZ),
        ("2. 2 × 03 = 06, pe două coloane:", "0 și 6", TURCOAZ),
        ("3. Coloana a doua:", "1 + 0 = 1", MOV),
        ("4. 1 × 03 = 03, pe două coloane:", "0 și 3", TURCOAZ),
        ("5. Restul:", "3 + 6 + 0 = 9     1 + 3 = 4", PORTOCALIU),
    ], pas=275)
    text(d, (2020, 1980), "Fără 0, câtul iese 27.", 58, PORTOCALIU, bold=True, ancora="lm")
    text(d, (2020, 2070), "Dar 2131 la aproape 100 dă cam 21.", 58, PORTOCALIU, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def pagina_1234():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "1234 ÷ 88: restul e prea mare", 120, MOV, bold=True)
    text(d, (1754, 300), "Restul trebuie să fie mai mic decât divizorul", 60, GRI)
    xs, ys, x_fin = asezare(d, 200, 520, 1234, 88, 2)
    eticheta_rand(d, x_fin + 60, ys[1], "1 × 12")
    eticheta_rand(d, x_fin + 60, ys[2], "3 × 12")
    text(d, (200, 1790), "Din așezare: câtul 13, restul 90", 72, GRI, ancora="lm")
    rezultat(d, 700, 2050, "14 rest 2")
    pasi(d, 2020, 560, [
        ("1. Restul, cu „ori 10, plus”:", "8 × 10 + 10 = 90", PORTOCALIU),
        ("2. 90 e mai mare decât 88. Deci:", "încă un 88 încape", ROZ),
        ("3. Câtul crește cu 1:", "13 + 1 = 14", MOV),
        ("4. Restul scade cu 88:", "90 − 88 = 2", PORTOCALIU),
    ], pas=300)
    text(d, (2020, 1860), "Verificare:", 58, GRI, ancora="lm")
    text(d, (2020, 1950), "14 × 88 + 2 = 1234", 80, MOV, bold=True, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def pagina_5678():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "5678 ÷ 92: transportul", 120, MOV, bold=True)
    text(d, (1754, 300), "O coloană poate da 10 sau mai mult. O scrii întreagă și mergi mai departe cu ea.", 60, GRI)
    xs, ys, x_fin = asezare(d, 200, 520, 5678, 92, 2)
    dreptunghi(d, (xs[1] - 110, ys[-1] - 80), (xs[1] + 110, ys[-1] + 120), PORTOCALIU, None, 8, 40)
    eticheta_rand(d, x_fin + 60, ys[1], "5 × 08")
    eticheta_rand(d, x_fin + 60, ys[2], "10 × 08")
    rezultat(d, 700, 2050, "61 rest 66")
    pasi(d, 2020, 520, [
        ("1. Coloana a doua: 6 + 4 = 10. O ții întreagă:", "10 × 08 = 80", TURCOAZ),
        ("2. Câtul, cu „ori 10, plus”:", "5 × 10 + 10 = 60", MOV),
        ("3. Restul, cu „ori 10, plus”:", "15 × 10 + 8 = 158", PORTOCALIU),
        ("4. 158 e mai mare decât 92. Câtul crește cu 1:", "60 + 1 = 61", MOV),
        ("5. Restul scade cu 92:", "158 − 92 = 66", PORTOCALIU),
    ], pas=260)
    text(d, (2020, 1900), "Verificare:", 58, GRI, ancora="lm")
    text(d, (2020, 1990), "61 × 92 + 66 = 5678", 80, MOV, bold=True, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def pagina_887():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "12345 ÷ 887: aproape de 1000", 120, MOV, bold=True)
    text(d, (1754, 300), "1000 are trei zerouri: bara stă înaintea ultimelor trei cifre, produsele pe trei coloane", 58, GRI)
    xs, ys, x_fin = asezare(d, 150, 520, 12345, 887, 3, cw=235)
    eticheta_rand(d, x_fin + 50, ys[1], "1 × 113")
    eticheta_rand(d, x_fin + 50, ys[2], "3 × 113")
    rezultat(d, 700, 2050, "13 rest 814")
    pasi(d, 2150, 520, [
        ("1. Cât îi lipsește lui 887 până la 1000?", "887 → 113", ROZ),
        ("2. 1 × 113 = 113, pe trei coloane:", "1, 1 și 3", TURCOAZ),
        ("3. Coloana a doua: 2 + 1 = 3", "3 × 113 = 339", TURCOAZ),
        ("4. Restul, cu „ori 10, plus”:", "7 × 10 + 10 = 80", PORTOCALIU),
        ("   apoi, cu ultima coloană:", "80 × 10 + 14 = 814", PORTOCALIU),
    ], pas=260)
    text(d, (2150, 1900), "814 e mai mic decât 887: gata.", 58, GRI, ancora="lm")
    text(d, (2150, 1990), "13 × 887 + 814 = 12345", 80, MOV, bold=True, ancora="lm")
    subsol(d, 3508, 2480)
    return img


# Fișa copilului: prima căsuță e modelul. Toate sunt fără transport și fără corectare.
FISA = [(1102, 88), (1223, 88), (3110, 89), (2031, 93), (4001, 91),
        (4554, 95), (5302, 96), (2415, 97), (1232, 89)]


def celula(d, x0, y0, n, div, model=False):
    lat, inalt = 740, 800
    dreptunghi(d, (x0, y0), (x0 + lat, y0 + inalt), MOV if model else GRI, None, 8 if model else 5, 30)
    sus, randuri, jos, cat, rest = calcul(n, div, 2)
    w0, cw, rh = 180, 120, 120
    bx, by = x0 + 40, y0 + 50
    xs = [bx + w0 + cw * i + cw / 2 for i in range(4)]
    ys = [by + rh * r + rh / 2 for r in range(4)]
    text(d, (bx + w0 / 2, ys[0]), str(div), 76, MOV, bold=True)
    dreptunghi(d, (bx + 30, ys[1] - 48), (bx + w0 - 30, ys[1] + 48), GRI, None, 4, 14)
    linie(d, (bx + w0, by), (bx + w0, ys[3] + rh / 2), MOV, 6)
    linie(d, (bx + w0 + cw * 2, by), (bx + w0 + cw * 2, ys[3] + rh / 2), MOV, 10)
    linie(d, (bx + w0, by + rh * 3 + 5), (bx + w0 + cw * 4 + 20, by + rh * 3 + 5), MOV, 6)
    for i, cifra in enumerate(sus):
        text(d, (xs[i], ys[0]), str(cifra), 76, MOV, bold=True)
    for r, rand in enumerate(randuri):
        for i in rand:
            dreptunghi(d, (xs[i] - 46, ys[r + 1] - 48), (xs[i] + 46, ys[r + 1] + 48), GRI, None, 4, 14)
    for i in range(4):
        dreptunghi(d, (xs[i] - 46, ys[3] - 40), (xs[i] + 46, ys[3] + 56), GRI, None, 4, 14)
    ya = y0 + 660
    text(d, (x0 + 50, ya), "câtul", 50, MOV, ancora="lm")
    dreptunghi(d, (x0 + 210, ya - 60), (x0 + 380, ya + 60), GRI, None, 4, 14)
    text(d, (x0 + 400, ya), "rest", 50, MOV, ancora="lm")
    dreptunghi(d, (x0 + 520, ya - 60), (x0 + 690, ya + 60), GRI, None, 4, 14)
    if model:
        text(d, (bx + w0 / 2, ys[1]), str(100 - div).zfill(2), 70, MOV, bold=True)
        for r, rand in enumerate(randuri):
            for i, cifra in rand.items():
                text(d, (xs[i], ys[r + 1]), str(cifra), 70, MOV, bold=True)
        for i, s in enumerate(jos):
            text(d, (xs[i], ys[3] + 8), str(s), 70, MOV, bold=True)
        text(d, (x0 + 295, ya), str(cat), 70, MOV, bold=True)
        text(d, (x0 + 605, ya), str(rest), 70, MOV, bold=True)
        text(d, (x0 + 10, y0 - 40), "Model:", 44, MOV, bold=True, ancora="lm")
    return cat, rest


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Aproape de 100, la împărțire", 100, MOV, bold=True)
    text(d, (130, 330), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (130, 450), "1. Sub divizor scrie cât îi lipsește până la 100 (la 97 scrii 03).", 46, MOV, ancora="lm")
    text(d, (130, 520), "2. Prima cifră coboară. O înmulțești cu ce lipsește și scrii produsul în căsuțe.", 46, MOV, ancora="lm")
    text(d, (130, 590), "3. Aduni coloana, înmulțești din nou, apoi aduni coloanele din dreapta barei.", 46, MOV, ancora="lm")
    for i, (n, div) in enumerate(FISA):
        x0 = 130 + (i % 3) * 760
        y0 = 720 + (i // 3) * 870
        celula(d, x0, y0, n, div, model=(i == 0))
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    # răspunsurile fișei, calculate cu metoda și comparate cu împărțirea adevărată
    for n, div in FISA:
        sus, randuri, jos, cat, rest = calcul(n, div, 2)
        assert max(jos) <= 9 and rest < div and (cat, rest) == divmod(n, div), (n, div)
        print(f"{n} ÷ {div}: {cat} rest {rest}")
    for n, div, k in [(1102, 88, 2), (2131, 97, 2), (1234, 88, 2), (5678, 92, 2), (12345, 887, 3)]:
        print(n, div, calcul(n, div, k)[2:], divmod(n, div))
    p = "3.05 - "
    salveaza([pagina_1102()], IESIRE / (p + "1 1102 la 88 pe coloane"))
    salveaza([pagina_2131()], IESIRE / (p + "2 2131 la 97, 0 in fata"))
    salveaza([pagina_1234()], IESIRE / (p + "3 1234 la 88, restul prea mare"))
    salveaza([pagina_5678()], IESIRE / (p + "4 5678 la 92, transportul"))
    salveaza([pagina_887()], IESIRE / (p + "5 12345 la 887, aproape de 1000"))
    salveaza([fisa_copilului()], IESIRE / (p + "6 Fisa copilului, aproape de 100 la impartire"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
