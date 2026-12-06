"""Materialele de printat pentru ghidul 2.05 - Aproape de 100 (Numere apropiate de o bază).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_05.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.05 - Aproape de 100/Materiale/`.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ,
                   dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 2" / "2.05 - Aproape de 100" / "Materiale"


def lat_text(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def text_colorat(d, xy, bucati, px, bold=True):
    """Text centrat pe xy, din bucăți de culori diferite: [("1", PORTOCALIU), ("32", ROZ)]."""
    total = sum(lat_text(t, px, bold) for t, _ in bucati)
    x = xy[0] - total / 2
    for t, col in bucati:
        text(d, (x, xy[1]), t, px, col, bold=bold, ancora="lm")
        x += lat_text(t, px, bold)


def sageata(d, a, b, col, grosime=14, varf=60):
    linie(d, a, b, col, grosime)
    ung = math.atan2(b[1] - a[1], b[0] - a[0])
    p1 = (b[0] - varf * math.cos(ung - 0.45), b[1] - varf * math.sin(ung - 0.45))
    p2 = (b[0] - varf * math.cos(ung + 0.45), b[1] - varf * math.sin(ung + 0.45))
    d.polygon([(b[0] * S, b[1] * S), (p1[0] * S, p1[1] * S), (p2[0] * S, p2[1] * S)], fill=col)


def schema(d, x0, y0, a, b, da, db, stanga, dreapta, antet_dreapta="cât lipsește"):
    """Așezarea în două coloane: numerele în stânga, ce le lipsește în dreapta, rezultatul sub linie.

    stanga, dreapta: listă de bucăți colorate pentru rândul rezultatului.
    """
    nx, dx, sep = x0 + 420, x0 + 1150, x0 + 800
    r1, r2, rez = y0 + 200, y0 + 460, y0 + 790
    text(d, (dx, y0 + 30), antet_dreapta, 56, GRI)
    linie(d, (sep, y0 + 90), (sep, y0 + 920), GRI, 8)
    text(d, (nx, r1), a, 190, MOV, bold=True)
    text(d, (x0 + 70, r2), "×", 150, MOV, bold=True)
    text(d, (nx, r2), b, 190, MOV, bold=True)
    text(d, (dx, r1), da, 170, ROZ, bold=True)
    text(d, (dx, r2), db, 170, ROZ, bold=True)
    linie(d, (x0, y0 + 620), (x0 + 1500, y0 + 620), MOV, 10)
    # crucea: primul număr cu ce îi lipsește celuilalt
    sageata(d, (nx + 190, r1 + 50), (dx - 150, r2 - 40), TURCOAZ, 14, 70)
    text_colorat(d, (nx, rez), stanga, 190)
    text_colorat(d, (dx, rez), dreapta, 190)


def pasi(d, x, y, randuri):
    """Pașii din dreapta paginii: (eticheta mică, rândul mare, culoarea rândului mare)."""
    for mic, mare, col in randuri:
        text(d, (x, y), mic, 58, GRI, ancora="lm")
        text(d, (x, y + 105), mare, 96, col, bold=True, ancora="lm")
        y += 290


def rezultat_final(d, x, y, t, eticheta="lipești:"):
    text(d, (x - 40, y), eticheta, 64, GRI, ancora="rm")
    text(d, (x, y), t, 220, MOV, bold=True, ancora="lm")


def doua_coloane():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "97 × 94 în două coloane", 120, MOV, bold=True)
    text(d, (1754, 300), "Înmulțim doar ce le lipsește până la 100", 64, GRI)
    schema(d, 260, 600, "97", "94", "3", "6", [("91", MOV)], [("18", ROZ)])
    rezultat_final(d, 900, 1840, "9118")
    pasi(d, 2080, 680, [
        ("1. Cât lipsește până la 100?", "97 → 3    94 → 6", ROZ),
        ("2. Stânga, în cruce, scazi:", "97 − 6 = 91", TURCOAZ),
        ("3. Dreapta, înmulțești ce lipsește:", "3 × 6 = 18", ROZ),
        ("4. Lipești stânga cu dreapta:", "9118", MOV),
    ])
    text(d, (2080, 1880), "Cealaltă cruce dă la fel: 94 − 3 = 91", 58, TURCOAZ, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def doua_cifre():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "97 × 98: în dreapta stau două cifre", 120, MOV, bold=True)
    text(d, (1754, 300), "100 are două zerouri, deci dreapta are mereu două cifre", 64, GRI)
    schema(d, 260, 600, "97", "98", "3", "2", [("95", MOV)], [("0", PORTOCALIU), ("6", ROZ)])
    rezultat_final(d, 900, 1840, "9506")
    pasi(d, 2080, 680, [
        ("1. Cât lipsește până la 100?", "97 → 3    98 → 2", ROZ),
        ("2. Stânga, în cruce:", "97 − 2 = 95", TURCOAZ),
        ("3. Dreapta:", "3 × 2 = 6, scris 06", ROZ),
        ("4. Lipești:", "9506", MOV),
    ])
    text(d, (2080, 1880), "Nu 956: aproape de 100 × 100,", 58, PORTOCALIU, ancora="lm")
    text(d, (2080, 1960), "deci rezultatul are patru cifre.", 58, PORTOCALIU, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def transportul():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "88 × 89: când dreapta nu mai încape", 120, MOV, bold=True)
    text(d, (1754, 300), "În dreapta au loc două cifre. A treia trece la stânga.", 64, GRI)
    x0, y0 = 260, 480
    schema(d, x0, y0, "88", "89", "12", "11", [("77", MOV)], [("1", PORTOCALIU), ("32", ROZ)])
    nx, dx = x0 + 420, x0 + 1150
    # rândul corectat: 1 trece la stânga
    y2 = y0 + 1130
    text_colorat(d, (nx, y2), [("78", MOV)], 190)
    text_colorat(d, (dx, y2), [("32", ROZ)], 190)
    linie(d, (x0 + 800, y0 + 1010), (x0 + 800, y2 + 110), GRI, 8)
    x_unu = dx - lat_text("132", 190) / 2 + lat_text("1", 190) / 2
    sageata(d, (x_unu - 20, y0 + 880), (nx + 150, y2 - 70), PORTOCALIU, 12, 60)
    rezultat_final(d, 900, 2050, "7832")
    pasi(d, 2080, 560, [
        ("1. Cât lipsește până la 100?", "88 → 12    89 → 11", ROZ),
        ("2. Stânga, în cruce:", "88 − 11 = 77", TURCOAZ),
        ("3. Dreapta:", "12 × 11 = 132", ROZ),
        ("4. 1 trece la stânga:", "77 + 1 = 78", PORTOCALIU),
        ("5. Lipești:", "7832", MOV),
    ])
    subsol(d, 3508, 2480)
    return img


def peste_100():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "103 × 104: peste 100", 120, MOV, bold=True)
    text(d, (1754, 300), "Numerele sunt peste 100, deci în cruce adunăm", 64, GRI)
    schema(d, 260, 600, "103", "104", "+3", "+4", [("107", MOV)], [("12", ROZ)], "cât e peste 100")
    rezultat_final(d, 900, 1840, "10712")
    pasi(d, 2080, 680, [
        ("1. Cu cât sunt peste 100?", "103 → 3    104 → 4", ROZ),
        ("2. Stânga, în cruce, aduni:", "103 + 4 = 107", TURCOAZ),
        ("3. Dreapta:", "3 × 4 = 12", ROZ),
        ("4. Lipești:", "10712", MOV),
    ])
    text(d, (2080, 1880), "Peste 100 × 100, deci peste 10000.", 58, TURCOAZ, ancora="lm")
    subsol(d, 3508, 2480)
    return img


FISA = [("97", "94"), ("98", "93"), ("95", "96"), ("92", "97"), ("99", "94"),
        ("93", "93"), ("96", "99"), ("91", "98"), ("94", "95")]


def celula(d, x0, y0, a, b, model=False):
    """O căsuță din fișă: aceeași așezare în două coloane, cu locuri goale de completat."""
    lat, inalt = 700, 830
    dreptunghi(d, (x0, y0), (x0 + lat, y0 + inalt), MOV if model else GRI, None, 8 if model else 5, 30)
    nx, dx, sep = x0 + 250, x0 + 530, x0 + 390
    r1, r2 = y0 + 130, y0 + 290
    linie(d, (sep, y0 + 50), (sep, y0 + 560), GRI, 5)
    text(d, (nx, r1), a, 110, MOV, bold=True)
    text(d, (x0 + 60, r2), "×", 90, MOV, bold=True)
    text(d, (nx, r2), b, 110, MOV, bold=True)
    for yy in (r1, r2):
        dreptunghi(d, (dx - 90, yy - 65), (dx + 90, yy + 65), GRI, None, 4, 18)
    linie(d, (x0 + 40, y0 + 390), (x0 + lat - 40, y0 + 390), MOV, 6)
    dreptunghi(d, (nx - 120, y0 + 420), (nx + 120, y0 + 540), GRI, None, 4, 18)
    dreptunghi(d, (dx - 120, y0 + 420), (dx + 120, y0 + 540), GRI, None, 4, 18)
    text(d, (x0 + 60, y0 + 690), "=", 90, MOV, bold=True)
    dreptunghi(d, (x0 + 130, y0 + 620), (x0 + lat - 50, y0 + 760), GRI, None, 4, 18)
    if model:
        text(d, (dx, r1), "3", 90, MOV, bold=True)
        text(d, (dx, r2), "6", 90, MOV, bold=True)
        text(d, (nx, y0 + 480), "91", 90, MOV, bold=True)
        text(d, (dx, y0 + 480), "18", 90, MOV, bold=True)
        text(d, (x0 + 385, y0 + 690), "9118", 100, MOV, bold=True)
        text(d, (x0 + 10, y0 - 40), "Model:", 44, MOV, bold=True, ancora="lm")


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Aproape de 100", 110, MOV, bold=True)
    text(d, (140, 330), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (140, 450), "1. În căsuțele din dreapta scrie cât îi lipsește fiecărui număr până la 100.", 46, MOV, ancora="lm")
    text(d, (140, 520), "2. Sub linie, în stânga: scazi în cruce. În dreapta: înmulțești ce lipsește.", 46, MOV, ancora="lm")
    text(d, (140, 590), "3. Lipești. În dreapta stau mereu două cifre: 6 se scrie 06.", 46, MOV, ancora="lm")
    for i, (a, b) in enumerate(FISA):
        x0 = 140 + (i % 3) * 760
        y0 = 700 + (i // 3) * 880
        celula(d, x0, y0, a, b, model=(i == 0))
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    for a, b in FISA:  # răspunsurile de pe fișă, calculate cu metoda și comparate cu produsul
        x, y = int(a), int(b)
        stanga, dreapta = x - (100 - y), (100 - x) * (100 - y)
        assert stanga * 100 + dreapta == x * y, (a, b)
        print(f"{a} × {b} = {x * y}")
    n = "2.05 - "
    salveaza([doua_coloane()], IESIRE / (n + "1 97 ori 94 in doua coloane"))
    salveaza([doua_cifre()], IESIRE / (n + "2 97 ori 98, in dreapta doua cifre"))
    salveaza([transportul()], IESIRE / (n + "3 88 ori 89, transportul"))
    salveaza([peste_100()], IESIRE / (n + "4 103 ori 104, peste 100"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, aproape de 100"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
