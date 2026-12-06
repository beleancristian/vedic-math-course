"""Materialele de printat pentru ghidul 4.02 - Înmulțirea și împărțirea cu numere cu bară.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_4_02.py``.
Scrie în `Ghiduri de predare/Treapta 4/4.02 - Inmultirea si impartirea cu numere cu bara/Materiale/`.

Cifra cu bară se scrie în texte cu bara combinată (U+0304), ca în ghid: „3 1̄”. Funcția `scrie` o desenează
ca cifră cu o linie deasupra, deci se vede și la printul alb-negru.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 4"
          / "4.02 - Inmultirea si impartirea cu numere cu bara" / "Materiale")
BARA = "̄"


def scrie(d, xy, t, px, culoare=MOV, bold=True, ancora="mm"):
    """Ca `text`, dar orice caracter urmat de U+0304 primește o linie deasupra (cifra cu bară)."""
    curat, cu_bara = "", []
    for ch in t:
        if ch == BARA:
            cu_bara.append(len(curat) - 1)
        else:
            curat += ch
    f = font(px, bold)
    x, y = xy[0] * S, xy[1] * S
    stanga = d.textbbox((x, y), curat, font=f, anchor=ancora)[0]
    d.text((x, y), curat, font=f, fill=culoare, anchor=ancora)
    vert = "l" + ancora[1]
    for i in cu_bara:
        xi = stanga + f.getlength(curat[:i])
        b = d.textbbox((xi, y), curat[i], font=f, anchor=vert)
        yb = b[1] - px * S * 0.10
        d.line([(b[0] - px * S * 0.02, yb), (b[2] + px * S * 0.02, yb)], fill=culoare, width=max(4, int(px * S * 0.075)))


# 1. Unde a dispărut transportul, 29 × 3
def transportul():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "29 × 3: unde a dispărut transportul?", 116, MOV, bold=True)
    panouri = [
        (190, "Drumul obișnuit", PORTOCALIU, [
            ("2 × 3 = 6", "6 zeci, adică 60"),
            ("9 × 3 = 27", "două cifre: trece peste zeci"),
            ("60 + 27 = 87", "cu transport"),
        ]),
        (1814, "Cu bară: 29 = 3 1̄", TURCOAZ, [
            ("3 × 3 = 9", "9 zeci, adică 90"),
            ("1̄ × 3 = 3̄", "scot 1 de trei ori: scot 3"),
            ("9 3̄ = 90 − 3 = 87", "fără transport"),
        ]),
    ]
    for x0, titlu, col, randuri in panouri:
        dreptunghi(d, (x0, 360), (x0 + 1504, 1960), col, None, 10, 40)
        scrie(d, (x0 + 752, 480), titlu, 84, col)
        y = 740
        for mare, mic in randuri:
            scrie(d, (x0 + 752, y), mare, 120, MOV)
            text(d, (x0 + 752, y + 150), mic, 56, GRI)
            y += 400
    text(d, (1754, 2130), "Transportul s-a mutat în scăderea de la sfârșit.", 80, ROZ, bold=True)
    text(d, (1754, 2250), "Pe abac, 90 − 3: scot o zece, pun 7.", 60, MOV)
    subsol(d, 3508, 2480)
    return img


# Grila de ciocolată: n x n pătrățele; rânduri tăiate jos, coloane tăiate în dreapta.
def hasura(d, a, b, col, directie, pas=34, grosime=6):
    """Hașură în dreptunghiul a-b: directie +1 = linii „/”, -1 = linii „\”."""
    (x0, y0), (x1, y1) = a, b
    h = y1 - y0
    k = x0 - h
    while k < x1:
        # linia pleacă de jos (sau de sus) din x = k și urcă (coboară) la 45 de grade
        ya, yb = (y1, y0) if directie > 0 else (y0, y1)
        xa, xb = k, k + h
        if xa < x0:  # tăiem la marginea din stânga
            ya += (x0 - xa) * (-1 if directie > 0 else 1)
            xa = x0
        if xb > x1:  # și la cea din dreapta
            yb -= (xb - x1) * (-1 if directie > 0 else 1)
            xb = x1
        if xa < xb:
            linie(d, (xa, ya), (xb, yb), col, grosime)
        k += pas


def ciocolata(d, x0, y0, celula, randuri_taiate=0, coloane_taiate=0, colorat=True, n=10):
    for r in range(n):
        for c in range(n):
            a = (x0 + c * celula, y0 + r * celula)
            b = (a[0] + celula, a[1] + celula)
            rand_t = r >= n - randuri_taiate
            col_t = c >= n - coloane_taiate
            if colorat and rand_t:
                hasura(d, a, b, ROZ, +1, pas=celula / 5, grosime=5)
            if colorat and col_t:
                hasura(d, a, b, TURCOAZ, -1, pas=celula / 5, grosime=5)
            dreptunghi(d, a, b, MOV if colorat else GRI, None, 3, 4)
    if colorat and randuri_taiate and coloane_taiate:
        a = (x0 + (n - coloane_taiate) * celula, y0 + (n - randuri_taiate) * celula)
        dreptunghi(d, a, (x0 + n * celula, y0 + n * celula), MOV, None, 16, 6)


# 2. Fișa copilului: ciocolata de 100
def fisa_ciocolata():
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Ciocolata de 100", 110, MOV, bold=True)
    text(d, (160, 340), "Numele: ______________________", 58, MOV, ancora="lm")
    celula = 96
    blocuri = [
        (470, "1. 9 × 9. Taie ultimul rând și ultima coloană.",
         ["Am tăiat pe rând: ____", "Am tăiat pe coloană: ____", "Au rămas: ____",
          "Pătrățelul din colț", "l-am tăiat de ____ ori."]),
        (1720, "2. 8 × 9. Taie ultimele 2 rânduri și ultima coloană.",
         ["Am tăiat pe rânduri: ____", "Am tăiat pe coloană: ____", "Au rămas: ____",
          "În colț sunt ____ pătrățele,", "fiecare tăiat de ____ ori."]),
    ]
    for y, titlu, intrebari in blocuri:
        text(d, (160, y), titlu, 56, MOV, bold=True, ancora="lm")
        ciocolata(d, 160, y + 90, celula, colorat=False)
        yy = y + 180
        for q in intrebari:
            text(d, (1180, yy), q, 50, MOV, ancora="lm")
            yy += 90 if q in ("Pătrățelul din colț", "În colț sunt ____ pătrățele,") else 150
    text(d, (160, 2980), "3. Completează: două bare fac ______ .", 60, MOV, bold=True, ancora="lm")
    scrie(d, (160, 3130), "1̄ × 1̄ dă ____        2̄ × 1̄ dă ____", 60, MOV, bold=False, ancora="lm")
    subsol(d, 2480, 3508)
    return img


# 3. Ciocolata, 9 × 9 (pe ecran)
def ciocolata_9x9():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Ciocolata: 9 × 9", 116, MOV, bold=True)
    x0, y0, celula = 230, 330, 185
    ciocolata(d, x0, y0, celula, 1, 1)
    # etichetele fâșiilor
    text(d, (x0 + 4.5 * celula, y0 + 10 * celula + 70), "un rând tăiat: 10", 56, ROZ, bold=True)
    x = 2280
    rand = [
        ("100 de pătrățele", MOV, 76, True),
        ("tai un rând: 10", ROZ, 68, True),
        ("tai o coloană: 10", TURCOAZ, 68, True),
        ("", MOV, 40, False),
        ("Pătrățelul din colț", MOV, 64, False),
        ("l-am tăiat de două ori!", MOV, 64, True),
        ("Îl pun înapoi o dată.", MOV, 64, False),
        ("", MOV, 40, False),
        ("100 − 10 − 10 + 1 = 81", MOV, 76, True),
        ("", MOV, 30, False),
        ("1̄ × 1̄ dă plus 1", VERDE, 84, True),
        ("Două bare fac plus.", VERDE, 84, True),
    ]
    y = 470
    for t, col, px, b in rand:
        if t:
            scrie(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.55)
    subsol(d, 3508, 2480)
    return img


# 4. Două bare fac plus, 38 × 49
def doua_bare():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Două bare fac plus: 38 × 49", 116, MOV, bold=True)
    # numerele rescrise, unul sub altul, cu liniile: stânga, cruce, dreapta
    cx, ys, yj, dx = 560, 700, 1150, 170
    scrie(d, (cx - dx, ys), "4", 190, MOV)
    scrie(d, (cx + dx, ys), "2̄", 190, MOV)
    scrie(d, (cx - dx, yj), "5", 190, MOV)
    scrie(d, (cx + dx, yj), "1̄", 190, MOV)
    linie(d, (cx - dx, ys + 110), (cx - dx, yj - 140), ROZ, 16)
    linie(d, (cx + dx, ys + 110), (cx + dx, yj - 140), TURCOAZ, 16)
    linie(d, (cx - dx + 50, ys + 100), (cx + dx - 50, yj - 130), PORTOCALIU, 16)
    linie(d, (cx + dx - 50, ys + 100), (cx - dx + 50, yj - 130), PORTOCALIU, 16)
    scrie(d, (cx, 450), "38 și 49", 70, GRI, bold=False)
    scrie(d, (cx, 1420), "38 = 4 2̄", 72, MOV)
    scrie(d, (cx, 1530), "49 = 5 1̄", 72, MOV)
    x = 1180
    pasi = [
        ("1. Stânga", ROZ, "4 × 5 = 20", "în minte: 20"),
        ("2. În cruce", PORTOCALIU, "4 × 1̄: scot 4    2̄ × 5: scot 10", "scot 14:  200 − 14 = 186"),
        ("3. Dreapta", TURCOAZ, "2̄ × 1̄: două bare, deci plus 2", "1860 + 2 = 1862"),
    ]
    y = 470
    for titlu, col, calc, minte in pasi:
        text(d, (x, y), titlu, 64, col, bold=True, ancora="lm")
        scrie(d, (x, y + 120), calc, 80, MOV, ancora="lm")
        scrie(d, (x, y + 240), minte, 80, col, ancora="lm")
        y += 420
    dreptunghi(d, (190, 1780), (3318, 2230), GRI, None, 6, 40)
    text(d, (1754, 1880), "Fără bare:  stânga 12,  cruce 59,  dreapta 72", 64, MOV)
    text(d, (1754, 2000), "Cu bare:  stânga 20,  cruce 14 de scos,  dreapta 2", 64, MOV, bold=True)
    text(d, (1754, 2130), "Același rezultat: 1862", 64, MOV)
    subsol(d, 3508, 2480)
    return img


# 5. Împărțirea cu bară, 893 ÷ 38
def impartirea():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "893 ÷ 38 pe două drumuri", 116, MOV, bold=True)
    text(d, (1754, 280), "Linia stă înaintea ultimei cifre:  8 9 | 3", 62, GRI)
    panouri = [
        (190, "38 obișnuit", "împart la 3, scad 8", PORTOCALIU, [
            ("8 la 3 dă 2, rest 2", MOV),
            ("29 − 8 × 2 = 13", MOV),
            ("13 la 3 ar da 4...", MOV),
            ("dar 13 − 8 × 4 nu se poate!", ROZ),
            ("corecție: 3, rest 4", ROZ),
            ("43 − 8 × 3 = 19", MOV),
        ]),
        (1814, "38 = 4 2̄", "împart la 4, adun 2", TURCOAZ, [
            ("8 la 4 dă 2, rest 0", MOV),
            ("9 + 2 × 2 = 13", MOV),
            ("13 la 4 dă 3, rest 1", MOV),
            ("13 + 2 × 3 = 19", MOV),
            ("nicio corecție", VERDE),
            ("", MOV),
        ]),
    ]
    for x0, titlu, sub, col, randuri in panouri:
        dreptunghi(d, (x0, 400), (x0 + 1504, 2010), col, None, 10, 40)
        scrie(d, (x0 + 752, 510), titlu, 90, col)
        text(d, (x0 + 752, 630), sub, 60, GRI, bold=True)
        y = 800
        for t, c in randuri:
            if t:
                text(d, (x0 + 752, y), t, 72, c, bold=True)
            y += 175
    text(d, (1754, 2140), "23 rest 19.  Verificare: 23 × 38 + 19 = 893", 76, MOV, bold=True)
    text(d, (1754, 2260), "Bara la indicator înseamnă că aduni.", 60, TURCOAZ, bold=True)
    subsol(d, 3508, 2480)
    return img


if __name__ == "__main__":
    n = "4.02 - "
    salveaza([transportul()], IESIRE / (n + "1 Unde a disparut transportul, 29 ori 3"))
    salveaza([fisa_ciocolata()], IESIRE / (n + "2 Fisa copilului, ciocolata de 100"))
    salveaza([ciocolata_9x9()], IESIRE / (n + "3 Ciocolata, 9 ori 9"))
    salveaza([doua_bare()], IESIRE / (n + "4 Doua bare fac plus, 38 ori 49"))
    salveaza([impartirea()], IESIRE / (n + "5 Impartirea cu bara, 893 impartit la 38"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
