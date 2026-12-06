"""Materialele de printat pentru ghidul 4.08 - Poate fi pătrat? (Suma cifrelor unui pătrat și ultima lui cifră).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_4_08.py``.
Scrie în `Ghiduri de predare/Treapta 4/4.08 - Poate fi patrat/Materiale/`.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   abac, cartonase, cerc, dreptunghi, linie, pagina, punct_pe_cerc, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 4"
          / "4.08 - Poate fi patrat" / "Materiale")

ULTIMA_BUNA = {0, 1, 4, 5, 6, 9}
SUMA_BUNA = {1, 4, 7, 9}

# Fișa copilului, punctul 3: 3 pică la ultima cifră, 3 la suma cifrelor, 2 trec (2116 = 46²; 7129 nu e pătrat).
FISA_TESTE = [4817, 3311, 2116, 5413, 5204, 7129, 2438, 2519]

# Detectivul de pătrate: 5 pătrate adevărate, 4 pică la ultima cifră, 3 la suma cifrelor, 3 impostori trec ambele teste.
PATRATE = [1024, 2809, 4489, 6561, 7744]
PICA_ULTIMA = [3427, 5162, 7843, 2918]
PICA_SUMA = [4136, 5321, 8219]
IMPOSTORI = [2026, 3139, 5044]
DETECTIV = [3427, 1024, 4136, 2026, 5162, 2809, 5044, 5321, 4489, 7843, 6561, 3139, 8219, 2918, 7744]


def suma(n):
    """Suma cifrelor redusă la o cifră, cu 9 în loc de 0."""
    return 9 if n % 9 == 0 else n % 9


def e_patrat(n):
    return math.isqrt(n) ** 2 == n


def verifica_datele():
    assert sorted(DETECTIV) == sorted(PATRATE + PICA_ULTIMA + PICA_SUMA + IMPOSTORI)
    assert all(e_patrat(n) for n in PATRATE)
    assert all(n % 10 not in ULTIMA_BUNA for n in PICA_ULTIMA)
    assert all(n % 10 in ULTIMA_BUNA and suma(n) not in SUMA_BUNA for n in PICA_SUMA)
    assert all(n % 10 in ULTIMA_BUNA and suma(n) in SUMA_BUNA and not e_patrat(n) for n in IMPOSTORI)
    assert [n % 10 in ULTIMA_BUNA and suma(n) in SUMA_BUNA for n in FISA_TESTE] == [
        False, False, True, False, False, True, False, False]
    assert e_patrat(2116) and not e_patrat(7129)


def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Ultima tijă o dă doar ultima cifră", 120, MOV, bold=True)
    # 49 pe două tije, 289 pe trei; tija unităților încadrată cu roz la amândouă
    text(d, (880, 400), "7 × 7 = 49", 96, MOV, bold=True)
    abac(d, 500, 520, (4, 9), "49", goala=1)
    text(d, (2380, 400), "17 × 17 = 289", 96, MOV, bold=True)
    abac(d, 1840, 520, (2, 8, 9), "289", goala=2)
    text(d, (1754, 2180), "Pe tija unităților stă 9 la amândouă: 17 se termină în 7, iar 7 × 7 = 49.", 64, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def cele_doua_cercuri():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Unde pot sta pătratele", 120, MOV, bold=True)
    panouri = [
        ((880, 1260), 10, ULTIMA_BUNA, TURCOAZ, "Ultima cifră", "pe cercul celor zece puncte",
         "Se termină doar în 0, 1, 4, 5, 6, 9."),
        ((2630, 1260), 9, SUMA_BUNA, ROZ, "Suma cifrelor", "pe cercul celor nouă puncte",
         "Suma cifrelor dă doar 1, 4, 7, 9."),
    ]
    r = 520
    for c, n, bune, col, titlu, sub, jos in panouri:
        text(d, (c[0], 390), titlu, 92, col, bold=True)
        text(d, (c[0], 500), sub, 56, GRI)
        cerc(d, c, r, GRI_DESCHIS, grosime=10)
        for k in range(n):
            p = punct_pe_cerc(c, r, k, n)
            eticheta = n if k == 0 else k
            valoare = 0 if (n == 10 and k == 0) else (9 if k == 0 else k)
            e = punct_pe_cerc(c, r + 140, k, n)
            if valoare in bune:
                cerc(d, p, 58, col, col, 4)
                text(d, e, str(eticheta), 96, col, bold=True)
            else:
                cerc(d, p, 40, GRI, ALB, 6)
                text(d, e, str(eticheta), 72, GRI)
        text(d, (c[0], 2080), jos, 66, MOV, bold=True)
    text(d, (880, 2170), "sus stau 10, 20, 30...: se termină în 0", 48, GRI)
    subsol(d, 3508, 2480)
    return img


def trei_intrebari():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Poate fi pătrat?", 120, MOV, bold=True)
    # stânga: drumul; dreapta: exemplul 7381
    x0, x1 = 160, 1900
    pasi = [
        (TURCOAZ, "1. Ultima cifră", "E 2, 3, 7 sau 8?"),
        (PORTOCALIU, "2. Suma cifrelor", "Dă 2, 3, 5, 6 sau 8?"),
    ]
    y = 380
    for col, titlu, intrebare in pasi:
        dreptunghi(d, (x0, y), (x1 - 520, y + 480), col, None, 10, 40)
        text(d, (x0 + 60, y + 130), titlu, 84, col, bold=True, ancora="lm")
        text(d, (x0 + 60, y + 300), intrebare, 72, MOV, ancora="lm")
        # săgeata spre „NU”
        linie(d, (x1 - 500, y + 240), (x1 - 330, y + 240), ROZ, 14)
        d.polygon([((x1 - 330) * S, (y + 200) * S), ((x1 - 270) * S, (y + 240) * S), ((x1 - 330) * S, (y + 280) * S)], fill=ROZ)
        text(d, (x1 - 400, y + 170), "da", 52, ROZ, bold=True)
        dreptunghi(d, (x1 - 250, y + 150), (x1 + 20, y + 330), ROZ, ROZ, 6, 30)
        text(d, (x1 - 115, y + 240), "NU", 80, ALB, bold=True)
        # săgeata în jos, spre pasul următor
        xm = (x0 + x1 - 520) / 2
        linie(d, (xm, y + 480), (xm, y + 580), MOV, 12)
        d.polygon([((xm - 36) * S, (y + 580) * S), ((xm + 36) * S, (y + 580) * S), (xm * S, (y + 630) * S)], fill=MOV)
        text(d, (xm + 70, y + 555), "nu", 52, MOV, bold=True, ancora="lm")
        y += 640
    dreptunghi(d, (x0, y), (x1 - 520, y + 480), VERDE, None, 10, 40)
    text(d, (x0 + 60, y + 130), "3. POATE", 84, VERDE, bold=True, ancora="lm")
    text(d, (x0 + 60, y + 300), "Caut pătratele vecine.", 72, MOV, ancora="lm")

    x = 2080
    randuri = [
        ("Exemplu: 7381", MOV, 90, True),
        ("", MOV, 30, False),
        ("Se termină în 1: bun.", TURCOAZ, 64, True),
        ("7 + 3 + 8 + 1 = 19", PORTOCALIU, 64, True),
        ("1 + 9 = 10;  1 + 0 = 1: bun.", PORTOCALIU, 64, True),
        ("Deci: poate.", VERDE, 64, True),
        ("", MOV, 40, False),
        ("85² = 7225", MOV, 72, True),
        ("86² = 7396", MOV, 72, True),
        ("7381 e între ele.", MOV, 64, False),
        ("", MOV, 30, False),
        ("Nu e pătrat.", ROZ, 90, True),
    ]
    y = 470
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.6)
    subsol(d, 3508, 2480)
    return img


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 170), "Poate fi pătrat?", 110, MOV, bold=True)
    text(d, (160, 310), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 420), "1. Completează tabelul. Suma cifrelor o aduni până rămâne o singură cifră.", 50, MOV, ancora="lm")
    coloane = [300, 800, 1300, 1800, 2180]
    capete = ["Numărul", "Pătratul", "Ultima cifră", "Suma cifrelor"]
    numere = list(range(1, 11)) + [13, 17, 24]
    y_sus, h_cap, h = 480, 110, 118
    y_jos = y_sus + h_cap + h * len(numere)
    dreptunghi(d, (coloane[0], y_sus), (coloane[-1], y_jos), MOV, None, 6, 20)
    linie(d, (coloane[0], y_sus + h_cap), (coloane[-1], y_sus + h_cap), MOV, 6)
    for xc in coloane[1:-1]:
        linie(d, (xc, y_sus), (xc, y_jos), GRI, 4)
    for i, cap in enumerate(capete):
        text(d, ((coloane[i] + coloane[i + 1]) / 2, y_sus + h_cap / 2), cap, 48, MOV, bold=True)
    for j, n in enumerate(numere):
        yc = y_sus + h_cap + h * j + h / 2
        if j:
            grosime = 6 if n == 13 else 3
            linie(d, (coloane[0], yc - h / 2), (coloane[-1], yc - h / 2), MOV if n == 13 else GRI_DESCHIS, grosime)
        text(d, ((coloane[0] + coloane[1]) / 2, yc), f"{n} × {n}", 58, MOV, bold=True)
    text(d, (160, 2240), "2. Un pătrat nu se termină niciodată în: ________________________", 50, MOV, ancora="lm")
    text(d, (160, 2340), "    Suma cifrelor unui pătrat nu dă niciodată: ___________________", 50, MOV, ancora="lm")
    text(d, (160, 2480), "3. Poate fi pătrat? Scrie NU sau POATE și de ce.", 50, MOV, ancora="lm")
    for i, n in enumerate(FISA_TESTE):
        x = 220 + (i // 4) * 1100
        y = 2600 + (i % 4) * 130
        text(d, (x, y), f"{chr(97 + i)})  {n}", 58, MOV, bold=True, ancora="lm")
        text(d, (x + 340, y), "________________", 50, GRI, ancora="lm")
    text(d, (160, 3200), "4. Pentru cele cu POATE: e pătrat sau nu? Caută pătratele vecine.", 50, MOV, ancora="lm")
    text(d, (160, 3310), "    ______________________________________________________", 50, GRI, ancora="lm")
    subsol(d, 2480, 3508)
    return img


def tabelul_patratelor():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Pătratele de la 30 la 99", 110, MOV, bold=True)
    text(d, (1754, 265), "Pentru nivelul greu și pentru cutia „poate”: între care pătrate stă numărul?", 52, GRI)
    lat = 3268 / 7
    for c, zeci in enumerate(range(3, 10)):
        x = 120 + c * lat
        col = [TURCOAZ, ROZ, PORTOCALIU, VERDE, MOV, TURCOAZ, ROZ][c]
        dreptunghi(d, (x + 12, 350), (x + lat - 12, 2330), GRI_DESCHIS, None, 4, 24)
        for u in range(10):
            n = zeci * 10 + u
            y = 440 + u * 190
            text(d, (x + lat * 0.40, y), f"{n}²", 62, col, bold=True, ancora="rm")
            text(d, (x + lat * 0.45, y), f"= {n * n}", 62, MOV, bold=u == 0, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def etichete_cutii():
    img, d = pagina(A4_LAT)
    randuri = [
        (ROZ, "NU", "ultima cifră e 2, 3, 7 sau 8"),
        (PORTOCALIU, "NU", "suma cifrelor dă 2, 3, 5, 6 sau 8"),
        (VERDE, "POATE", "trece ambele teste: caut pătratele vecine"),
    ]
    for i, (col, mare, mic) in enumerate(randuri):
        y = 120 + i * 780
        dreptunghi(d, (160, y), (3348, y + 700), col, None, 14, 50)
        text(d, (1754, y + 260), mare, 220, col, bold=True)
        text(d, (1754, y + 530), mic, 90, MOV, bold=True)
    text(d, (1754, 2440), "Se decupează pe liniile colorate și se pun lângă cele trei cutii.", 34, GRI)
    return img


def raspunsuri_detectiv():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Detectivul de pătrate · răspunsuri", 90, MOV, bold=True)
    text(d, (1240, 290), "Pentru profesor. Nu se arată copiilor.", 50, GRI)
    blocuri = [
        (ROZ, "Cutia „nu, ultima cifră”", [f"{n}: se termină în {n % 10}" for n in PICA_ULTIMA]),
        (PORTOCALIU, "Cutia „nu, suma cifrelor”",
         [f"{n}: {sum(map(int, str(n)))}, adică {suma(n)}" for n in PICA_SUMA]),
        (VERDE, "Cutia „poate”: pătrate adevărate", [f"{n} = {math.isqrt(n)}²" for n in PATRATE]),
        (TURCOAZ, "Cutia „poate”: impostori (2 puncte)",
         [f"{n}: între {math.isqrt(n)}² = {math.isqrt(n) ** 2} și {math.isqrt(n) + 1}² = {(math.isqrt(n) + 1) ** 2}"
          for n in IMPOSTORI]),
    ]
    y = 470
    for col, titlu, linii in blocuri:
        text(d, (200, y), titlu, 70, col, bold=True, ancora="lm")
        y += 120
        for l in linii:
            text(d, (280, y), l, 62, MOV, ancora="lm")
            y += 100
        y += 90
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    verifica_datele()
    n = "4.08 - "
    salveaza([pe_abac()], IESIRE / (n + "1 Pe abac, ultima tija"))
    salveaza([cele_doua_cercuri()], IESIRE / (n + "2 Unde pot sta patratele"))
    salveaza([trei_intrebari()], IESIRE / (n + "3 Poate fi patrat, drumul"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, poate fi patrat"))
    salveaza([tabelul_patratelor()], IESIRE / (n + "5 Tabelul patratelor de la 30 la 99"))
    salveaza(cartonase(DETECTIV, 170, MOV) + [etichete_cutii(), raspunsuri_detectiv()],
             IESIRE / (n + "6 Cartonase pentru Detectivul de patrate"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
