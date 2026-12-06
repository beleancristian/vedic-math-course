"""Materialele de printat pentru ghidul 1.09 - Mutarea pe tije.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_1_09.py``.
Scrie în `Ghiduri de predare/Treapta 1/1.09 - Mutarea pe tije/Materiale/`.
"""
import pathlib
import sys

from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, ROZ, S, TURCOAZ, VERDE,
                   abac, cartonase, cerc, dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 1" /
          "1.09 - Mutarea pe tije" / "Materiale")

# Geometria abacului din desen.py: tija i stă la x0 + 220 + 320 * i, grinda la y0 + 330, rama are 1200 înălțime.
MARG = 20


def sageata(d, a, b, col, grosime=16):
    """Săgeată orizontală de la a la b (b la dreapta lui a)."""
    linie(d, a, (b[0] - 60, b[1]), col, grosime)
    d.polygon([((b[0] - 80) * S, (b[1] - 45) * S), (b[0] * S, b[1] * S), ((b[0] - 80) * S, (b[1] + 45) * S)], fill=col)


def abac_mic(img, d, x, y, cifre, nume_tije, eticheta, scala, goale=(), virgula=None, px_tija=46, px_et=96):
    """Abacul din desen.py, micșorat cu `scala` și lipit în pagină la (x, y).

    goale: tijele încadrate cu roz (cele pe care în scris stă un zero nou).
    virgula: indicele tijei după care stă autocolantul cu virgula (pe grindă).
    Numele tijelor și eticheta se scriu direct în pagină, mai mari decât ar ieși prin micșorare.
    """
    n = len(cifre)
    lat, inalt = 120 + 320 * n, 1200
    sub, ds = pagina(((lat + 2 * MARG) * S, (inalt + 2 * MARG) * S))
    abac(ds, MARG, MARG, cifre, "", nume_tije=[""] * n)
    for i in goale:
        xt = MARG + 220 + i * 320
        dreptunghi(ds, (xt - 150, MARG + 20), (xt + 150, MARG + inalt - 20), ROZ, None, 10, 30)
    if virgula is not None:
        xv = MARG + 220 + virgula * 320 + 160
        # autocolantul: un punct roz pe grindă, între tije, cu virgula scrisă deasupra ramei
        cerc(ds, (xv, MARG + 330), 34, ROZ, ROZ, 4)
    mic = sub.resize((int(sub.width * scala), int(sub.height * scala)), Image.LANCZOS)
    img.paste(mic, (int(x * S), int(y * S)))
    X = lambda i: x + (MARG + 220 + i * 320) * scala
    jos = y + (MARG + inalt) * scala
    for i, nume in enumerate(nume_tije):
        text(d, (X(i), jos + 50), nume, px_tija, GRI)
    text(d, (x + (lat / 2 + MARG) * scala, jos + 170), eticheta, px_et, MOV, bold=True)
    if virgula is not None:
        text(d, (x + (MARG + 220 + virgula * 320 + 160) * scala, y - 120), ",", 150, ROZ, bold=True)
    return X


def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Pe abac: 47 × 10 și 47 × 100", 110, MOV, bold=True)
    text(d, (1754, 280), "Aceleași bile. Doar tijele s-au schimbat.", 60, GRI)
    tije = ["mii", "sute", "zeci", "unități"]
    sc, y0 = 0.66, 470
    lat = (120 + 320 * 4 + 2 * MARG) * sc
    xs = (110, 110 + lat + 270, 110 + 2 * (lat + 270))
    stari = [((0, 0, 4, 7), "47", ()), ((0, 4, 7, 0), "470", (3,)), ((4, 7, 0, 0), "4700", (2, 3))]
    for x0, (cifre, et, goale) in zip(xs, stari):
        abac_mic(img, d, x0, y0, cifre, tije, et, sc, goale)
    for i in range(2):
        a, b = xs[i] + lat + 35, xs[i + 1] - 35
        sageata(d, (a, 900), (b, 900), ROZ)
        text(d, ((a + b) / 2, 800), "× 10", 64, ROZ, bold=True)
        text(d, ((a + b) / 2, 1000), "o tijă", 42, ROZ)
        text(d, ((a + b) / 2, 1055), "la stânga", 42, ROZ)
    text(d, (1754, 1790), "Tija goală din dreapta e zeroul pe care îl scrii.", 76, ROZ, bold=True)
    text(d, (1754, 1960), "Ori 10: o tijă la stânga. Ori 100: două tije. Ori 1000: trei tije.", 66, MOV, bold=True)
    text(d, (1754, 2110), "Împărțit la 10, 100, 1000: la fel de multe tije, spre dreapta.", 66, MOV)
    subsol(d, 3508, 2480)
    return img


def casute(d, x, y, cifre, cel, px, noi=(), taiate=()):
    """Un rând de căsuțe; cifrele din `noi` (zerourile scrise nou) sunt roz, cele din `taiate` gri și tăiate."""
    for i, c in enumerate(cifre):
        a, b = (x + i * (cel + 20), y), (x + i * (cel + 20) + cel, y + cel)
        if i in taiate:
            dreptunghi(d, a, b, GRI, None, 4, 20)
        else:
            dreptunghi(d, a, b, MOV, GRI_DESCHIS if c else None, 6, 20)
        if c:
            col = ROZ if i in noi else (GRI if i in taiate else MOV)
            text(d, (a[0] + cel / 2, y + cel / 2), c, px, col, bold=True)
        if i in taiate and c:
            linie(d, (a[0] + 40, y + cel - 40), (b[0] - 40, y + 40), GRI, 10)


def casele_cifrelor():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Casele cifrelor", 120, MOV, bold=True)
    text(d, (1754, 300), "Pe hârtie, căsuțele sunt tijele abacului", 60, GRI)
    # stânga: înmulțirea
    cel, pas = 190, 210
    x0 = 700
    capete = ["zeci de mii", "mii", "sute", "zeci", "unități"]
    for i, c in enumerate(capete):
        text(d, (x0 + i * pas + cel / 2, 470), c, 36, GRI)
    randuri = [
        ("47", ["", "", "", "4", "7"], ()),
        ("47 × 10", ["", "", "4", "7", "0"], (4,)),
        ("47 × 100", ["", "4", "7", "0", "0"], (3, 4)),
        ("47 × 1000", ["4", "7", "0", "0", "0"], (2, 3, 4)),
    ]
    for r, (et, cifre, noi) in enumerate(randuri):
        y = 540 + r * 250
        text(d, (x0 - 50, y + cel / 2), et, 70, MOV, bold=True, ancora="rm")
        casute(d, x0, y, cifre, cel, 110, noi)
    text(d, (x0 + 2.5 * pas - 10, 1600), "Câte zerouri are, cu atâtea locuri", 52, MOV, bold=True)
    text(d, (x0 + 2.5 * pas - 10, 1680), "se mută cifrele spre stânga.", 52, MOV, bold=True)
    text(d, (x0 + 2.5 * pas - 10, 1780), "Pe locurile goale scrii 0.", 52, ROZ, bold=True)
    linie(d, (2020, 430), (2020, 1900), GRI_DESCHIS, 8)
    # dreapta: împărțirea, cu zeroul din mijloc
    x1 = 2380
    text(d, (2750, 470), "Drumul înapoi", 76, TURCOAZ, bold=True)
    for i, c in enumerate(["mii", "sute", "zeci", "unități"]):
        text(d, (x1 + i * pas + cel / 2, 600), c, 36, GRI)
    text(d, (x1 - 40, 670 + cel / 2), "4070", 64, MOV, bold=True, ancora="rm")
    casute(d, x1, 670, ["4", "0", "7", "0"], cel, 110)
    text(d, (x1 - 40, 1010 + cel / 2), "÷ 10", 64, TURCOAZ, bold=True, ancora="rm")
    casute(d, x1, 1010, ["", "4", "0", "7", "0"], cel, 110, noi=(2,), taiate=(4,))
    text(d, (2750, 1300), "Cifrele merg un loc la dreapta.", 48, MOV, bold=True)
    text(d, (2750, 1380), "Zeroul de la capăt iese.", 48, MOV, bold=True)
    text(d, (2750, 1480), "Zeroul din mijloc rămâne.", 48, ROZ, bold=True)
    text(d, (2750, 1640), "4070 ÷ 10 = 407", 76, TURCOAZ, bold=True)
    text(d, (1754, 2110), "Verific cu drumul înapoi: 407 × 10 = 4070", 72, VERDE, bold=True)
    subsol(d, 3508, 2480)
    return img


def cu_virgula():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Doar pentru Y: 4,7 × 10 și 4,7 × 100", 104, MOV, bold=True)
    text(d, (1754, 280), "Virgula stă pe loc, între două tije. Bilele se mută spre stânga.", 58, GRI)
    tije = ["sute", "zeci", "unități", "zecimi"]
    sc, y0 = 0.66, 470
    lat = (120 + 320 * 4 + 2 * MARG) * sc
    xs = (110, 110 + lat + 270, 110 + 2 * (lat + 270))
    stari = [((0, 0, 4, 7), "4,7", ()), ((0, 4, 7, 0), "47", ()), ((4, 7, 0, 0), "470", (2,))]
    for x0, (cifre, et, goale) in zip(xs, stari):
        abac_mic(img, d, x0, y0, cifre, tije, et, sc, goale, virgula=2)
    for i in range(2):
        a, b = xs[i] + lat + 35, xs[i + 1] - 35
        sageata(d, (a, 900), (b, 900), ROZ)
        text(d, ((a + b) / 2, 800), "× 10", 64, ROZ, bold=True)
    text(d, (1754, 1790), "4,7 × 10 = 47. Nu 4,70: acolo n-ai mutat nimic.", 72, ROZ, bold=True)
    text(d, (1754, 1960), "În scris: cifrele merg la stânga, adică virgula sare la dreapta.", 64, MOV, bold=True)
    text(d, (1754, 2110), "E același lucru, văzut din două părți.", 60, MOV)
    subsol(d, 3508, 2480)
    return img


FISA_1 = [
    ("36 × 10", 5), ("36 × 100", 5), ("52 × 1000", 5), ("30 × 100", 5),
    ("4700 ÷ 10", 5), ("4070 ÷ 10", 5), ("63000 ÷ 1000", 5), ("800 ÷ 100", 5),
]
FISA_2 = ["58 × 100", "5800 ÷ 10", "90 × 1000", "9000 ÷ 100"]
FISA_3 = [("58", "5800"), ("9000", "90"), ("7", "7000"), ("640", "64")]


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Mutarea pe tije", 100, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 56, MOV, ancora="lm")
    text(d, (160, 440), "1. Scrie rezultatul în căsuțe, câte o cifră în fiecare. Apoi scrie-l pe linie.", 44, MOV, ancora="lm")
    cel, pas = 140, 160
    xc = 760
    for i, c in enumerate([("zeci de", "mii"), ("mii",), ("sute",), ("zeci",), ("unități",)]):
        for k, bucata in enumerate(reversed(c)):
            text(d, (xc + i * pas + cel / 2, 580 - k * 42), bucata, 34, GRI)
    for r, (enunt, n) in enumerate(FISA_1):
        y = 620 + r * 180
        text(d, (160, y + cel / 2), f"{chr(97 + r)}) {enunt}", 56, MOV, bold=True, ancora="lm")
        casute(d, xc, y, [""] * n, cel, 80)
        text(d, (xc + 5 * pas + 30, y + cel / 2), "= __________", 56, MOV, ancora="lm")
    y = 620 + 8 * 180 + 60
    text(d, (160, y), "2. Înainte să calculezi: iese mai mare sau mai mic? Încercuiește. Apoi calculează.", 44, MOV, ancora="lm")
    for r, enunt in enumerate(FISA_2):
        yy = y + 110 + r * 115
        text(d, (160, yy), f"{chr(97 + r)}) {enunt}", 56, MOV, bold=True, ancora="lm")
        text(d, (900, yy), "mai mare  /  mai mic", 50, MOV, ancora="lm")
        text(d, (1560, yy), "= __________", 56, MOV, ancora="lm")
    y = y + 110 + 4 * 115 + 60
    text(d, (160, y), "3. Cu cât am înmulțit sau am împărțit? Scrie × sau ÷ și numărul.", 44, MOV, ancora="lm")
    for r, (a, b) in enumerate(FISA_3):
        col, rand = r % 2, r // 2
        x, yy = 160 + col * 1140, y + 120 + rand * 130
        text(d, (x, yy), f"{chr(97 + r)}) {a}  ____________  =  {b}", 56, MOV, bold=True, ancora="lm")
    subsol(d, 2480, 3508)
    return img


ETICHETE = [
    ("ZM", "zeci de mii", MOV), ("M", "mii", MOV), ("S", "sute", MOV), ("Z", "zeci", MOV), ("U", "unități", MOV),
    (",", "virgula · doar pentru Y", ROZ), ("z", "zecimi · doar pentru Y", ROZ), ("s", "sutimi · doar pentru Y", ROZ),
]


def etichete_scaune():
    pagini = []
    for start in range(0, len(ETICHETE), 2):
        img, d = pagina(A4_PORT)
        for k, (litera, nume, col) in enumerate(ETICHETE[start:start + 2]):
            y = 120 + k * 1700
            dreptunghi(d, (160, y), (2320, y + 1560), col, None, 12, 50)
            text(d, (1240, y + (640 if litera != "," else 250)), litera, 900 if litera != "," else 1100, col, bold=True)
            text(d, (1240, y + 1360), nume, 110, col, bold=True)
        text(d, (1240, 3450), "Se taie pe linia din mijloc. Câte o etichetă pe fiecare scaun.", 40, GRI)
        linie(d, (80, 1750), (2400, 1750), GRI_DESCHIS, 4)
        pagini.append(img)
    return pagini


if __name__ == "__main__":
    n = "1.09 - "
    salveaza([pe_abac()], IESIRE / (n + "1 Pe abac, 47 ori 10 si ori 100"))
    salveaza([casele_cifrelor()], IESIRE / (n + "2 Casele cifrelor"))
    salveaza([cu_virgula()], IESIRE / (n + "3 Doar pentru Y, cu virgula"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului"))
    cifre = [0] * 6 + list(range(1, 10)) + [2, 3, 5, 6, 8]
    salveaza(etichete_scaune() + cartonase(cifre, 320, MOV), IESIRE / (n + "5 Etichete si cifre pentru Scaunele cu locuri"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
