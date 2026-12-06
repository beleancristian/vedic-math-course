"""Materialele de printat pentru ghidul 2.12 - Verificarea înmulțirii prin suma cifrelor.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_12.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.12 - Verificarea inmultirii prin suma cifrelor/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, MOV, PORTOCALIU, ROZ, TURCOAZ, VERDE,
                   abac, cerc, dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 2"
          / "2.12 - Verificarea inmultirii prin suma cifrelor" / "Materiale")

# Detectivul: șase înmulțiri „rezolvate”; a doua are o cifră schimbată (verificarea o prinde),
# a patra are două cifre vecine inversate (verificarea n-o prinde). Corect: 47 × 52 = 2444; 37 × 23 = 851.
DETECTIV = [(24, 13, 312), (47, 52, 2344), (36, 25, 900), (37, 23, 815), (58, 16, 928), (34, 26, 884)]


def cifra(n):
    """Suma cifrelor redusă la o cifră, cu 9 în loc de 0."""
    return 9 if n % 9 == 0 else n % 9


def cei_patru_pasi():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Verificarea prin suma cifrelor", 120, MOV, bold=True)
    text(d, (1754, 330), "23 × 14 face 322. E corect?", 84, ROZ, bold=True)
    carduri = [
        (1, TURCOAZ, "Aduni cifrele fiecărui număr",
         [("23:  2 + 3 = 5", 110, MOV, True), ("14:  1 + 4 = 5", 110, MOV, True)]),
        (2, ROZ, "Înmulțești cele două sume",
         [("5 × 5 = 25", 110, MOV, True), ("2 + 5 = 7", 110, MOV, True), ("Trebuie să dea 7.", 64, ROZ, True)]),
        (3, PORTOCALIU, "Aduni cifrele rezultatului",
         [("322:  3 + 2 + 2 = 7", 110, MOV, True), ("Rezultatul dă 7.", 64, PORTOCALIU, True)]),
        (4, VERDE, "Compari",
         [("7 și 7", 150, VERDE, True), ("Se potrivește: aproape sigur bine.", 64, MOV, False)]),
    ]
    lat, inalt = 1534, 860
    for idx, (nr, col, titlu, randuri) in enumerate(carduri):
        x = 180 + (idx % 2) * (lat + 80)
        y = 480 + (idx // 2) * (inalt + 70)
        dreptunghi(d, (x, y), (x + lat, y + inalt), col, None, 10, 40)
        cerc(d, (x + 120, y + 120), 70, col, col, 4)
        text(d, (x + 120, y + 120), str(nr), 90, ALB, bold=True)
        text(d, (x + 230, y + 120), titlu, 66, col, bold=True, ancora="lm")
        inaltimi = [int(px * 1.45) for _, px, _, _ in randuri]
        yy = y + 250 + (inalt - 280 - sum(inaltimi)) / 2
        for (t, px, c, b), h in zip(randuri, inaltimi):
            text(d, (x + lat / 2, yy + h / 2), t, px, c, bold=b)
            yy += h
    subsol(d, 3508, 2480)
    return img


def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Pe abac: 23 × 14 = 322", 120, MOV, bold=True)
    x0, y0 = 420, 480
    abac(d, x0, y0, (3, 2, 2), "322")
    tije = [x0 + 220 + i * 320 for i in range(3)]
    for i, (x, c) in enumerate(zip(tije, "322")):
        text(d, (x, y0 - 90), c, 100, ROZ, bold=True)
        if i:
            text(d, (x - 160, y0 - 90), "+", 90, ROZ, bold=True)
    x = 1900
    randuri = [
        ("Atingi fiecare tijă și aduni:", GRI, 70, False),
        ("", MOV, 20, False),
        ("3 + 2 + 2 = 7", ROZ, 130, True),
        ("", MOV, 50, False),
        ("23 dă 5, iar 14 dă 5.", MOV, 76, False),
        ("5 × 5 = 25, adică 7.", MOV, 76, False),
        ("", MOV, 50, False),
        ("7 și 7: se potrivește.", VERDE, 96, True),
    ]
    y = 760
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.7)
    text(d, (1754, 2230), "Nu ștergi abacul: aduni cu ochii ce stă pe tije.", 72, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def prinde_si_scapa():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Ce prinde și ce scapă verificarea", 120, MOV, bold=True)
    panouri = [
        (150, ROZ, "O prinde", [
            ("43 × 48 face 2024?", 96, MOV, True),
            ("43 dă 7, iar 48 dă 3.", 74, MOV, False),
            ("7 × 3 = 21, adică 3.", 74, MOV, False),
            ("2024 dă 8.", 74, MOV, False),
            ("", 50, MOV, False),
            ("3 și 8: nu se potrivesc.", 80, ROZ, True),
            ("Sigur e greșit.", 80, ROZ, True),
            ("", 50, MOV, False),
            ("Corect e 2064, care dă 3.", 62, GRI, False),
        ]),
        (1794, PORTOCALIU, "O scapă", [
            ("32 × 38 face 1126?", 96, MOV, True),
            ("32 dă 5, iar 38 dă 2.", 74, MOV, False),
            ("5 × 2 = 10, adică 1.", 74, MOV, False),
            ("1126 dă 1.", 74, MOV, False),
            ("", 50, MOV, False),
            ("1 și 1: se potrivesc.", 80, PORTOCALIU, True),
            ("Și totuși e greșit!", 80, PORTOCALIU, True),
            ("", 50, MOV, False),
            ("Corect e 1216.", 62, GRI, False),
            ("Cifrele 1 și 2 s-au inversat.", 62, GRI, False),
        ]),
    ]
    for x, col, titlu, randuri in panouri:
        dreptunghi(d, (x, 400), (x + 1564, 1900), col, None, 10, 40)
        text(d, (x + 782, 530), titlu, 96, col, bold=True)
        y = 700
        for t, px, c, b in randuri:
            h = int(px * 1.5)
            if t:
                text(d, (x + 782, y + h / 2), t, px, c, bold=b)
            y += h
    text(d, (1754, 2110), "Nu se potrivește: sigur greșit.   Se potrivește: aproape sigur bine.", 80, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def fisa_detectivului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 200), "Fișa detectivului", 110, MOV, bold=True)
    text(d, (160, 360), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 480), "Unele înmulțiri de mai jos sunt greșite. Găsește-le cu suma cifrelor.", 54, MOV, ancora="lm")
    text(d, (160, 560), "În căsuțe scrii cifra pe care o dă fiecare număr, adunând cifrele.", 54, MOV, ancora="lm")
    coloane = [120, 900, 1200, 1500, 1800, 2080, 2360]
    capete = [("Înmulțirea",), ("primul", "număr dă"), ("al doilea", "dă"), ("trebuie", "să dea"),
              ("rezultatul", "dă"), ("bine sau", "greșit?")]
    h = 185

    def tabel(y_sus, randuri):
        y_jos = y_sus + 170 + h * len(randuri)
        dreptunghi(d, (coloane[0], y_sus), (coloane[-1], y_jos), MOV, None, 6, 20)
        linie(d, (coloane[0], y_sus + 170), (coloane[-1], y_sus + 170), MOV, 6)
        for xc in coloane[1:-1]:
            linie(d, (xc, y_sus), (xc, y_jos), GRI, 4)
        for i, cap in enumerate(capete):
            xm = (coloane[i] + coloane[i + 1]) / 2
            if len(cap) == 1:
                text(d, (xm, y_sus + 85), cap[0], 46, MOV, bold=True)
            else:
                text(d, (xm, y_sus + 58), cap[0], 42, MOV, bold=True)
                text(d, (xm, y_sus + 112), cap[1], 42, MOV, bold=True)
        for j, r in enumerate(randuri):
            y = y_sus + 170 + j * h
            if j:
                linie(d, (coloane[0], y), (coloane[-1], y), GRI, 3)
            if r:
                text(d, (coloane[0] + 40, y + h / 2), f"{j + 1}.", 52, GRI, ancora="lm")
                text(d, ((coloane[0] + coloane[1]) / 2 + 40, y + h / 2), r, 60, MOV, bold=True)
        return y_jos

    randuri = [f"{a} × {b} = {c}" for a, b, c in DETECTIV]
    tabel(650, randuri)
    text(d, (160, 2060), "Verificările mele (cu colegul)", 66, MOV, bold=True, ancora="lm")
    tabel(2140, [None] * 5)
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    for a, b, c in DETECTIV:
        print(f"{a} × {b} scris {c}, corect {a * b}; control {cifra(cifra(a) * cifra(b))}, rezultatul dă {cifra(c)}")
    n = "2.12 - "
    salveaza([cei_patru_pasi()], IESIRE / (n + "1 Verificarea in patru pasi"))
    salveaza([pe_abac()], IESIRE / (n + "2 Pe abac, 23 ori 14"))
    salveaza([prinde_si_scapa()], IESIRE / (n + "3 Ce prinde si ce scapa"))
    salveaza([fisa_detectivului()], IESIRE / (n + "4 Fisa detectivului"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
