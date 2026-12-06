"""Materialele de printat pentru ghidul 3.11 - Primul cu primul și ultimul cu ultimul.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_3_11.py``.
Scrie în `Ghiduri de predare/Treapta 3/3.11 - Primul cu primul si ultimul cu ultimul/Materiale/`.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   abac, cerc, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 3"
          / "3.11 - Primul cu primul si ultimul cu ultimul" / "Materiale")

# Fișa copilului: șase împărțiri exacte cu împărțitor terminat în 1, 3, 7 sau 9, una cu împărțitor par
# (două variante, se alege cu mijlocul) și o capcană (împărțitor terminat în 5).
FISA = [(1449, 23), (3431, 47), (986, 29), (2072, 37), (5074, 59), (4661, 79), (3276, 52), (1995, 35)]

# Jocul „Ultima cifră fulger”: 17 împărțiri exacte (împărțitor terminat în 1, 3, 7 sau 9, cât de două cifre),
# apoi trei capcane pe ultimul rând: două cu rest și una cu împărțitor terminat în 5.
JOC = [(73, 59), (37, 52), (31, 37), (53, 47), (43, 28), (67, 34), (69, 76), (83, 45), (57, 62),
       (39, 86), (97, 23), (61, 93), (77, 68), (89, 41), (33, 96), (47, 19), (79, 64)]
CAPCANE = [(4310, 73), (3433, 47), (2745, 45)]


def latime(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def rand_colorat(d, x_centru, y, bucati, px, bold=True):
    """Un rând de text din bucăți colorate diferit, centrat pe x_centru. bucati: [(text, culoare), ...]."""
    total = sum(latime(t, px, bold) for t, _ in bucati)
    x = x_centru - total / 2
    pozitii = []
    for t, col in bucati:
        w = latime(t, px, bold)
        text(d, (x, y), t, px, col, bold=bold, ancora="lm")
        pozitii.append((x, x + w))
        x += w
    return pozitii


def sageata(d, a, b, col, grosime=14, varf=50):
    linie(d, a, b, col, grosime)
    ux, uy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    p1 = (b[0] + ux * varf, b[1] + uy * varf)
    p2 = (b[0] - uy * varf * 0.6, b[1] + ux * varf * 0.6)
    p3 = (b[0] + uy * varf * 0.6, b[1] - ux * varf * 0.6)
    d.polygon([(p[0] * S, p[1] * S) for p in (p1, p2, p3)], fill=col)


def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Pe abac: 73 × 59 = 4307", 120, MOV, bold=True)
    x0, y0 = 260, 470
    abac(d, x0, y0, (4, 3, 0, 7), "4307", goala=3)
    x = 1900
    randuri = [
        ("Patru produse:", GRI, 70, False),
        ("7 × 5     7 × 9     3 × 5", MOV, 76, True),
        ("și 3 × 9 = 27", ROZ, 96, True),
        ("", MOV, 40, False),
        ("Pe tija unităților ajunge", MOV, 76, False),
        ("doar 3 × 9 = 27:", MOV, 76, False),
        ("7 rămâne pe unități,", ROZ, 76, True),
        ("2 trece la zeci.", ROZ, 76, True),
    ]
    y = 700
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.75)
    text(d, (1754, 2230), "Ultima cifră a rezultatului vine doar din ultimele cifre.", 72, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def tabelul_ultimelor_cifre():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "În ce se termină produsul?", 110, MOV, bold=True)
    rand_colorat(d, 1754, 275, [("Pe rândul lui 3 caut 7 și citesc sus: 9.   ", GRI), ("3 × 9 = 27", ROZ)], 58, bold=False)
    x0, y0 = 170, 380
    cel_l, cel_h = 196, 172
    cap_l = 250
    # capul de tabel: cifra câtului
    text(d, (x0 + cap_l + 5 * cel_l, y0 - 10), "cifra câtului", 44, GRI)
    y_cap = y0 + 60
    for u in range(10):
        cx = x0 + cap_l + u * cel_l + cel_l / 2
        text(d, (cx, y_cap), str(u), 70, MOV, bold=True)
    text(d, (x0 + cap_l / 2, y_cap), "×", 70, GRI, bold=True)
    y_sus = y_cap + 60
    linie(d, (x0, y_sus), (x0 + cap_l + 10 * cel_l, y_sus), MOV, 6)
    linie(d, (x0 + cap_l, y0 + 10), (x0 + cap_l, y_sus + 9 * cel_h), MOV, 6)
    for i, m in enumerate(range(1, 10)):
        y = y_sus + i * cel_h
        cy = y + cel_h / 2
        if m in (1, 3, 7, 9):
            col, eticheta = TURCOAZ, "fiecare cifră o dată"
        elif m == 5:
            col, eticheta = ROZ, "doar 0 și 5"
        else:
            col, eticheta = PORTOCALIU, "cifre pare, de două ori"
        if i:
            linie(d, (x0, y), (x0 + cap_l + 10 * cel_l, y), GRI_DESCHIS, 4)
        text(d, (x0 + cap_l / 2, cy), str(m), 80, col, bold=True)
        for u in range(10):
            cx = x0 + cap_l + u * cel_l + cel_l / 2
            if m == 3 and u == 9:
                cerc(d, (cx, cy), 72, ROZ, ROZ, 4)
                text(d, (cx, cy), str(m * u % 10), 70, ALB, bold=True)
            else:
                text(d, (cx, cy), str(m * u % 10), 70, col, bold=m in (1, 3, 7, 9))
        text(d, (x0 + cap_l + 10 * cel_l + 60, cy), eticheta, 50, col, bold=True, ancora="lm")
    text(d, (x0 + 20, y_sus + 9 * cel_h + 90), "ultima cifră a împărțitorului: coloana din stânga", 44, GRI, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def ambele_capete():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "4307 ÷ 73 se împarte exact", 110, MOV, bold=True)
    # împărțirea mare, cu capetele colorate
    y = 400
    poz = rand_colorat(d, 1754, y, [("43", TURCOAZ), ("0", GRI), ("7", ROZ), ("  ÷  ", GRI), ("7", TURCOAZ), ("3", ROZ)], 210)
    panouri = [
        (150, TURCOAZ, "Primul cu primul: zecile", [
            ("Acopăr ultimele două cifre: 43.", 62, MOV, False),
            ("43 la 7 dă 6.", 80, MOV, True),
            ("73 × 6 = 438", 80, MOV, True),
            ("mai mult decât 430: nu încape.", 62, MOV, False),
            ("Micșorez: 73 × 5 = 365. Încape.", 62, MOV, False),
            ("Zecile: 5", 110, TURCOAZ, True),
        ]),
        (1794, ROZ, "Ultimul cu ultimul: unitățile", [
            ("Se termină în 7 și în 3.", 62, MOV, False),
            ("3 ori cât se termină în 7?", 80, MOV, True),
            ("3 × 9 = 27", 80, MOV, True),
            ("", 62, MOV, False),
            ("", 62, MOV, False),
            ("Unitățile: 9", 110, ROZ, True),
        ]),
    ]
    for x, col, titlu, randuri in panouri:
        dreptunghi(d, (x, 620), (x + 1564, 1680), col, None, 10, 40)
        text(d, (x + 782, 730), titlu, 76, col, bold=True)
        yy = 860
        for t, px, c, b in randuri:
            h = int(px * 1.6)
            if t:
                text(d, (x + 782, yy + h / 2), t, px, c, bold=b)
            yy += h
    rand_colorat(d, 1754, 1890, [("Câtul: ", MOV), ("5", TURCOAZ), ("9", ROZ)], 130)
    text(d, (1754, 2110), "Verific: 73 × 59 = 4307", 76, VERDE, bold=True)
    subsol(d, 3508, 2480)
    return img


def impartitorul_par():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "1932 ÷ 42: împărțitorul e par", 110, MOV, bold=True)
    x = 220
    randuri = [
        ("Primul cu primul:", TURCOAZ, 70, True),
        ("19 la 4 dă 4;  42 × 4 = 168 încape în 193.  Zecile: 4", MOV, 64, False),
        ("", MOV, 30, False),
        ("Ultimul cu ultimul:", ROZ, 70, True),
        ("2 × 1 = 2   și   2 × 6 = 12.  Amândouă se termină în 2.", MOV, 64, False),
        ("Două variante: 41 sau 46.", ROZ, 80, True),
    ]
    y = 380
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.65)
    # axa cu mijlocul
    ya = 1560
    xa, xb = 400, 3100
    linie(d, (xa, ya), (xb, ya), MOV, 10)

    def pozitie(v):
        return xa + (v - 40) / 10 * (xb - xa)

    for v in (40, 41, 45, 46, 50):
        xv = pozitie(v)
        mare = v in (41, 45, 46)
        linie(d, (xv, ya - (50 if mare else 35)), (xv, ya + (50 if mare else 35)), MOV if mare else GRI, 8)
        col = ROZ if v in (41, 46) else (PORTOCALIU if v == 45 else GRI)
        text(d, (xv, ya + 120), str(v), 84 if mare else 64, col, bold=mare)
    x45 = pozitie(45)
    text(d, (x45, ya - 330), "mijlocul", 56, PORTOCALIU, bold=True)
    text(d, (x45, ya - 220), "42 × 45 = 1890", 70, PORTOCALIU, bold=True)
    x1932 = pozitie(45 + (1932 - 1890) / 42)
    sageata(d, (x1932, ya - 330), (x1932, ya - 110), VERDE)
    text(d, (x1932 + 60, ya - 360), "1932", 84, VERDE, bold=True, ancora="lm")
    text(d, (1754, 1980), "1932 e peste 1890, deci cifra mare: 46.", 84, VERDE, bold=True)
    text(d, (1754, 2140), "Verific: 42 × 46 = 1932", 70, MOV)
    text(d, (1754, 2270), "Sub mijloc alegi cifra mică, peste mijloc cifra mare.", 58, GRI)
    subsol(d, 3508, 2480)
    return img


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Primul cu primul și ultimul cu ultimul", 88, MOV, bold=True)
    text(d, (160, 340), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 460), "Înainte să începi, te întrebi:", 54, MOV, bold=True, ancora="lm")
    intrebari = ["Iese exact?", "Câtul are două cifre?", "Împărțitorul nu se termină în 0 sau 5?"]
    y = 545
    for q in intrebari:
        dreptunghi(d, (180, y - 28), (236, y + 28), MOV, None, 5, 8)
        text(d, (270, y), q, 52, MOV, ancora="lm")
        y += 80
    text(d, (160, y + 20), "Toate împărțirile de pe fișă ies exact.", 46, GRI, ancora="lm")
    text(d, (160, y + 95), "Dacă da la toate: primul cu primul, ultimul cu ultimul. Dacă nu, scrie „nu merge”.", 46, GRI, ancora="lm")
    coloane = [120, 840, 1180, 1520, 1900, 2360]
    capete = [("Împărțirea",), ("primul", "(zecile)"), ("ultimul", "(unitățile)"), ("câtul",), ("verificarea", "(bifezi)")]
    h = 240
    y_sus = 1020
    randuri = [f"{a} ÷ {b}" for a, b in FISA]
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
            text(d, (xm, y_sus + 112), cap[1], 40, MOV)
    for j, r in enumerate(randuri):
        y = y_sus + 170 + j * h
        if j:
            linie(d, (coloane[0], y), (coloane[-1], y), GRI, 3)
        text(d, (coloane[0] + 40, y + h / 2), f"{j + 1}.", 50, GRI, ancora="lm")
        text(d, ((coloane[0] + coloane[1]) / 2 + 50, y + h / 2), r, 70, MOV, bold=True)
    text(d, (160, y_jos + 90), "La 7: împărțitorul e par, deci ai două variante. Alege cu mijlocul.", 48, MOV, ancora="lm")
    text(d, (160, y_jos + 170), "Verificarea: înmulțești pe abac câtul cu împărțitorul, sau cu suma cifrelor.", 48, MOV, ancora="lm")
    subsol(d, 2480, 3508)
    return img


def cartonase_joc():
    """20 de cartonașe: 17 împărțiri exacte și 3 capcane pe ultimul rând. Numărul mic din colț e al cartonașului."""
    img, d = pagina(A4_PORT)
    lat, inalt, marg, spatiu = 530, 610, 120, 40
    toate = [(a * b, a) for a, b in JOC] + CAPCANE
    for i, (dd, dv) in enumerate(toate):
        x = marg + (i % 4) * (lat + spatiu)
        y = 180 + (i // 4) * (inalt + spatiu)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        text(d, (x + lat / 2, y + inalt / 2 - 60), str(dd), 130, MOV, bold=True)
        text(d, (x + lat / 2, y + inalt / 2 + 90), f"÷ {dv}", 110, ROZ, bold=True)
        text(d, (x + 50, y + 60), str(i + 1), 40, GRI, ancora="lm")
    text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
    return [img]


if __name__ == "__main__":
    for a, b in FISA:
        print("fișa:", a, "÷", b, "=", divmod(a, b))
    for i, (a, b) in enumerate([(a * b, a) for a, b in JOC] + CAPCANE, 1):
        print("cartonaș", i, ":", a, "÷", b, "->", divmod(a, b))
    n = "3.11 - "
    salveaza([pe_abac()], IESIRE / (n + "1 Pe abac, 73 ori 59"))
    salveaza([tabelul_ultimelor_cifre()], IESIRE / (n + "2 In ce se termina produsul"))
    salveaza([ambele_capete()], IESIRE / (n + "3 4307 impartit la 73, de la ambele capete"))
    salveaza([impartitorul_par()], IESIRE / (n + "4 1932 impartit la 42, impartitorul par"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, primul si ultimul"))
    salveaza(cartonase_joc(), IESIRE / (n + "6 Cartonase pentru jocul Ultima cifra fulger"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
