"""Materialele de printat pentru ghidul 5.01 - Numărul ascuns (ecuații într-un pas, doi pași, trei pași).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_5_01.py``.
Scrie în `Ghiduri de predare/Treapta 5/5.01 - Numarul ascuns/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, ROZ, S, TURCOAZ,
                   dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 5"
          / "5.01 - Numarul ascuns" / "Materiale")


def sageata(d, a, b, col, grosime=14):
    """Săgeată orizontală de la a la b (spre dreapta sau spre stânga)."""
    semn = 1 if b[0] > a[0] else -1
    linie(d, a, (b[0] - semn * 60, b[1]), col, grosime)
    d.polygon([((b[0] - semn * 80) * S, (b[1] - 42) * S), (b[0] * S, b[1] * S),
               ((b[0] - semn * 80) * S, (b[1] + 42) * S)], fill=col)


def nod(d, x, y, t, col, plin=False):
    dreptunghi(d, (x - 140, y - 90), (x + 140, y + 90), col, col if plin else ALB, 8, 40)
    text(d, (x, y), t, 96, ALB if plin else col, bold=True)


def drum(d, y0, ecuatie, dus, intors, verificare, xs):
    """Un exemplu: rândul de sus e drumul lui x (dus), rândul de jos e drumul întors, de la coadă."""
    text(d, (xs[0] - 140, y0), ecuatie, 96, MOV, bold=True, ancora="lm")
    ys, yj = y0 + 230, y0 + 510
    text(d, (250, ys), "dus", 60, MOV, bold=True, ancora="lm")
    text(d, (250, yj), "întors", 60, ROZ, bold=True, ancora="lm")
    noduri_sus, operatii = dus
    for i, t in enumerate(noduri_sus):
        nod(d, xs[i], ys, t, ROZ if t == "x" else (GRI if t == "?" else MOV), plin=(t == "x"))
    for i, op in enumerate(operatii):
        sageata(d, (xs[i] + 150, ys), (xs[i + 1] - 150, ys), MOV)
        text(d, ((xs[i] + xs[i + 1]) / 2, ys - 75), op, 72, MOV, bold=True)
    noduri_jos, inverse = intors
    for i, t in enumerate(noduri_jos):
        nod(d, xs[i], yj, t, ROZ, plin=(i == 0))
    for i, op in enumerate(inverse):
        sageata(d, (xs[i + 1] - 150, yj), (xs[i] + 150, yj), ROZ)
        text(d, ((xs[i] + xs[i + 1]) / 2, yj - 75), op, 72, ROZ, bold=True)
    text(d, (xs[0] - 140, yj + 190), verificare, 64, TURCOAZ, bold=True, ancora="lm")


def drumul_dus_si_intors():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Drumul lui x, dus și întors", 120, MOV, bold=True)
    text(d, (1754, 290), "La întoarcere desfaci de la coadă: plus devine minus, ori devine împărțit", 60, GRI)
    drum(d, 470, "3x + 5 = 20",
         (["x", "?", "20"], ["× 3", "+ 5"]),
         (["5", "15", "20"], ["÷ 3", "− 5"]),
         "Verific: pun 5 în locul lui x.   3 × 5 + 5 = 20", (760, 1560, 2360))
    linie(d, (250, 1270), (3258, 1270), GRI_DESCHIS, 6)
    drum(d, 1400, "4(2x + 3) = 44",
         (["x", "?", "?", "44"], ["× 2", "+ 3", "× 4"]),
         (["4", "8", "11", "44"], ["÷ 2", "− 3", "÷ 4"]),
         "Verific: pun 4 în locul lui x.   2 × 4 + 3 = 11;  11 × 4 = 44", (760, 1560, 2360, 3060))
    subsol(d, 3508, 2480)
    return img


def cub(d, x, y, taiat=False):
    """Un cub de 56 cu colțul din stânga jos în (x, y)."""
    if taiat:
        dreptunghi(d, (x, y - 56), (x + 56, y), GRI, ALB, 4, 8)
        linie(d, (x + 6, y - 50), (x + 50, y - 6), ROZ, 6)
        linie(d, (x + 50, y - 50), (x + 6, y - 6), ROZ, 6)
    else:
        dreptunghi(d, (x, y - 56), (x + 56, y), TURCOAZ, TURCOAZ, 4, 8)


def cuburi(d, cx, y, n_plin, n_taiat=0):
    """Rânduri de câte 5 cuburi, centrate pe cx, pornind de jos de la y. Cele tăiate vin deasupra."""
    toate = [False] * n_plin + [True] * n_taiat
    for i, taiat in enumerate(toate):
        x = cx - 160 + (i % 5) * 66
        cub(d, x, y - (i // 5) * 66, taiat)
    return y - ((len(toate) + 4) // 5) * 66


def sac(d, x, y):
    """Un sac cu x (numărul ascuns), 110 lat, cu baza în y."""
    dreptunghi(d, (x, y - 130), (x + 110, y), ROZ, ROZ, 4, 34)
    linie(d, (x + 30, y - 140), (x + 80, y - 140), ROZ, 14)
    text(d, (x + 55, y - 62), "x", 76, ALB, bold=True)


def balanta(d, cx, stanga, dreapta, eticheta_sus=None):
    """stanga: (saci, cuburi, cuburi_taiate); dreapta: (cuburi, cuburi_taiate)."""
    yb, yt = 1640, 1380
    d.polygon([((cx - 100) * S, yb * S), ((cx + 100) * S, yb * S), (cx * S, (yt + 10) * S)], fill=MOV)
    dreptunghi(d, (cx - 170, yb), (cx + 170, yb + 36), MOV, MOV, 4, 12)
    linie(d, (cx - 300, yt), (cx + 300, yt), MOV, 18)
    for px in (cx - 280, cx + 280):
        linie(d, (px, yt), (px, yt - 60), MOV, 12)
        dreptunghi(d, (px - 200, yt - 90), (px + 200, yt - 60), MOV, MOV, 4, 12)
    ys = yt - 100
    saci, c_st, t_st = stanga
    lx = cx - 280
    y = ys
    if saci:
        lat = saci * 110 + (saci - 1) * 15
        for i in range(saci):
            sac(d, lx - lat / 2 + i * 125, y)
        y -= 160
    y = cuburi(d, lx, y, c_st, t_st) if (c_st or t_st) else y
    c_dr, t_dr = dreapta
    y2 = cuburi(d, cx + 280, ys, c_dr, t_dr)
    if eticheta_sus:
        text(d, (lx, min(y, y2) - 60), eticheta_sus, 72, ROZ, bold=True)
        text(d, (cx + 280, min(y, y2) - 60), eticheta_sus, 72, ROZ, bold=True)


def balanta_pagina():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Balanța stă dreaptă", 120, MOV, bold=True)
    text(d, (1754, 290), "Un sac cu x cântărește cât numărul ascuns. Un cub cântărește 1.", 60, GRI)
    panouri = [
        (620, "1. Cele două părți sunt egale", ((3, 5, 0), (20, 0)), None, "3x + 5 = 20"),
        (1754, "2. Scot 5 din fiecare parte", ((3, 0, 5), (15, 5)), "− 5", "3x = 15"),
        (2888, "3. Împart în 3 părți egale", ((1, 0, 0), (5, 0)), None, "x = 5"),
    ]
    for cx, titlu, (st, dr), et, ec in panouri:
        text(d, (cx, 640), titlu, 58, MOV, bold=True)
        balanta(d, cx, st, dr, et)
        text(d, (cx, 1860), ec, 104, MOV, bold=True)
    for x in (1187, 2321):
        linie(d, (x, 570), (x, 1940), GRI_DESCHIS, 6)
    text(d, (1754, 2130), "Ce faci într-o parte, faci și în cealaltă. Balanța rămâne dreaptă.", 72, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Numărul ascuns", 110, MOV, bold=True)
    text(d, (160, 340), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 470), "1. Află numărul ascuns. Apoi pune-l în locul lui x și verifică.", 54, MOV, ancora="lm")
    ecuatii = ["x + 58 = 100", "x − 24 = 39", "7x = 56", "x ÷ 6 = 9",
               "5x + 4 = 39", "9x − 8 = 64", "x ÷ 3 + 6 = 14", "3(2x + 1) = 27"]
    y = 640
    for i, e in enumerate(ecuatii, 1):
        text(d, (160, y), f"{i})", 58, GRI, bold=True, ancora="lm")
        text(d, (260, y), e, 66, MOV, bold=True, ancora="lm")
        text(d, (1000, y), "x = ______", 58, MOV, ancora="lm")
        text(d, (1400, y), "Verific:", 52, MOV, ancora="lm")
        linie(d, (1600, y + 30), (2320, y + 30), GRI, 4)
        linie(d, (160, y + 110), (2320, y + 110), GRI_DESCHIS, 4)
        y += 225
    y += 40
    text(d, (160, y), "2. Mașina de numere. M-am gândit la un număr. L-am înmulțit", 54, MOV, ancora="lm")
    text(d, (160, y + 85), "cu 6, am scăzut 5 și mi-a ieșit 37.", 54, MOV, ancora="lm")
    text(d, (160, y + 210), "Ecuația: ____________________     x = ______", 58, MOV, ancora="lm")
    text(d, (160, y + 330), "Verific:", 52, MOV, ancora="lm")
    linie(d, (360, y + 360), (2320, y + 360), GRI, 4)
    y += 490
    text(d, (160, y), "3. Scrie povestea mașinii pentru ecuația 5x + 2 = 37.", 54, MOV, ancora="lm")
    linie(d, (160, y + 150), (2320, y + 150), GRI, 4)
    linie(d, (160, y + 270), (1800, y + 270), GRI, 4)
    text(d, (1900, y + 250), "x = ______", 58, MOV, ancora="lm")
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "5.01 - "
    salveaza([drumul_dus_si_intors()], IESIRE / (n + "1 Drumul lui x, dus si intors"))
    salveaza([balanta_pagina()], IESIRE / (n + "2 Balanta"))
    salveaza([fisa_copilului()], IESIRE / (n + "3 Fisa copilului, numarul ascuns"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
