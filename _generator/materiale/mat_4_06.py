"""Materialele de printat pentru ghidul 4.06 - Pătratul lângă 50.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_4_06.py``.
Scrie în `Ghiduri de predare/Treapta 4/4.06 - Patratul langa 50/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, ROZ, S, TURCOAZ,
                   cartonase, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 4"
          / "4.06 - Patratul langa 50" / "Materiale")
MOV_DESCHIS = "#D9DAEE"
TURCOAZ_DESCHIS = "#CCEEF2"
ROZ_DESCHIS = "#FAD1DE"


def latime(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def rand_colorat(d, x_centru, y, bucati, px, bold=True):
    """Un rând de text din bucăți colorate diferit, centrat pe x_centru. bucati: [(text, culoare), ...]."""
    total = sum(latime(t, px, bold) for t, _ in bucati)
    x = x_centru - total / 2
    for t, col in bucati:
        text(d, (x, y), t, px, col, bold=bold, ancora="lm")
        x += latime(t, px, bold)


def sageata(d, x1, x2, y, col=GRI, gros=12):
    linie(d, (x1, y), (x2, y), col, gros)
    d.polygon([(x2 * S, (y - 34) * S), ((x2 + 56) * S, y * S), (x2 * S, (y + 34) * S)], fill=col)


def parti(n, baza=50):
    """Stânga și dreapta, cu transportul făcut. Întoarce (stânga, dreapta ca text cu 2 sau 3 cifre)."""
    cifre = 2 if baza == 50 else 3
    p = n * n
    return p // 10 ** cifre, f"{p % 10 ** cifre:0{cifre}d}"


# 1. Scara de lângă 50: 41²...49² în oglindă cu 51²...59²

def scara():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Pătratele de lângă 50", 116, MOV, bold=True)
    text(d, (1754, 285), "Stânga: 25 plus sau minus distanța. Dreapta: distanța la pătrat, cu două cifre.", 56, GRI)

    def intrare(x_egal, y, n, px=80):
        st, dr = parti(n)
        text(d, (x_egal - 40, y), f"{n}²", px, MOV, bold=True, ancora="rm")
        text(d, (x_egal, y), "=", px, GRI, bold=True)
        x = x_egal + 50
        text(d, (x, y), str(st), px, ROZ, bold=True, ancora="lm")
        x += latime(str(st), px) + 30
        w = latime(dr, px)
        dreptunghi(d, (x - 16, y - 58), (x + w + 16, y + 58), TURCOAZ, None, 5, 18)
        text(d, (x, y), dr, px, TURCOAZ, bold=True, ancora="lm")

    # capul: 50² = 2500
    y0 = 470
    dreptunghi(d, (1290, y0 - 85), (2218, y0 + 85), MOV, MOV_DESCHIS, 5, 30)
    intrare(1640, y0, 50, 84)
    text(d, (820, 640), "sub 50", 54, GRI, bold=True)
    text(d, (1754, 640), "departe de 50", 46, GRI, bold=True)
    text(d, (2690, 640), "peste 50", 54, GRI, bold=True)
    for k in range(1, 10):
        y = 780 + (k - 1) * 172
        if k % 2:
            dreptunghi(d, (240, y - 80), (3268, y + 80), GRI_DESCHIS, GRI_DESCHIS, 1, 24)
        intrare(800, y, 50 - k)
        text(d, (1754, y), str(k), 80, MOV, bold=True)
        intrare(2640, y, 50 + k)
    subsol(d, 3508, 2480)
    return img


# 2. Regula pe exemple: 53², 47² sus; 63² și 503² jos

def exemplu(d, y, n, baza=50):
    dist = n - baza
    semn = "+" if dist > 0 else "−"
    jum = 25 if baza == 50 else 250
    stanga_bruta = jum + dist
    dreapta_bruta = dist * dist
    cifre = 2 if baza == 50 else 3
    st, dr = parti(n, baza)
    px_nr = 150 if n < 100 else 120
    text(d, (360, y), f"{n}²", px_nr, MOV, bold=True)
    sageata(d, 590, 660, y)
    # cât de departe
    dreptunghi(d, (760, y - 140), (1180, y + 140), GRI, None, 6, 32)
    text(d, (970, y - 70), f"departe de {baza}", 40, GRI)
    text(d, (970, y + 40), f"{semn}{abs(dist)}", 96, MOV, bold=True)
    # stânga
    dreptunghi(d, (1250, y - 140), (1960, y + 140), ROZ, None, 8, 32)
    text(d, (1605, y - 70), "stânga", 40, GRI)
    text(d, (1605, y + 40), f"{jum} {semn} {abs(dist)} = {stanga_bruta}", 76, ROZ, bold=True)
    # dreapta
    dreptunghi(d, (2030, y - 140), (2740, y + 140), TURCOAZ, None, 8, 32)
    text(d, (2385, y - 70), f"dreapta, {cifre} cifre", 40, GRI)
    pd = f"{dreapta_bruta:0{cifre}d}"
    text(d, (2385, y + 40), f"{abs(dist)} × {abs(dist)} = {pd}", 76, TURCOAZ, bold=True)
    # rezultatul
    px_r = 130 if baza == 50 else 104
    rand_colorat(d, 3110, y - 10, [(str(st), ROZ), (dr, TURCOAZ)], px_r)
    if len(str(dreapta_bruta)) > cifre:
        text(d, (3110, y + 105), f"1 trece în stânga: {stanga_bruta} + 1 = {st}", 38, ROZ, bold=True)


def regula():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Pătratul lângă 50", 116, MOV, bold=True)
    text(d, (1754, 270), "Cât de departe e de 50? Stânga: 25 plus sau minus. Dreapta: distanța la pătrat.", 54, GRI)
    exemplu(d, 530, 53)
    exemplu(d, 870, 47)
    linie(d, (240, 1110), (3268, 1110), GRI_DESCHIS, 6)
    exemplu(d, 1370, 63)
    exemplu(d, 1710, 503, 500)
    text(d, (1754, 2020), "Lângă 500: 250 în loc de 25, iar dreapta are trei cifre.", 60, MOV, bold=True)
    text(d, (1754, 2140), "Dacă dreapta iese prea lungă, prima cifră trece în stânga.", 60, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


# 3. Pătratul tăiat: 53 × 53 = 2500 + 150 + 150 + 9

def patratul_taiat():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "De ce 25 + 3?", 116, MOV, bold=True)
    text(d, (1754, 270), "Un pătrat de 53 pe 53, tăiat în bucăți", 58, GRI)
    u = 27  # pixeli pentru o unitate
    a, b = 50 * u, 3 * u
    x0, y0 = 380, 520
    dreptunghi(d, (x0, y0), (x0 + a, y0 + a), MOV, MOV_DESCHIS, 6, 0)
    dreptunghi(d, (x0 + a, y0), (x0 + a + b, y0 + a), TURCOAZ, TURCOAZ_DESCHIS, 6, 0)
    dreptunghi(d, (x0, y0 + a), (x0 + a, y0 + a + b), TURCOAZ, TURCOAZ_DESCHIS, 6, 0)
    dreptunghi(d, (x0 + a, y0 + a), (x0 + a + b, y0 + a + b), ROZ, ROZ_DESCHIS, 6, 0)
    text(d, (x0 + a / 2, y0 + a / 2 - 70), "50 × 50", 90, MOV, bold=True)
    text(d, (x0 + a / 2, y0 + a / 2 + 60), "2500", 90, MOV, bold=True)
    text(d, (x0 + a / 2, y0 + a / 2 + 170), "25 de sute", 54, MOV)
    # cotele
    text(d, (x0 + a / 2, y0 - 50), "50", 54, GRI, bold=True)
    text(d, (x0 + a + b / 2, y0 - 50), "3", 54, GRI, bold=True)
    text(d, (x0 - 60, y0 + a / 2), "50", 54, GRI, bold=True)
    text(d, (x0 - 60, y0 + a + b / 2), "3", 54, GRI, bold=True)
    # etichetele fâșiilor, în afara lor
    xr = x0 + a + b + 50
    linie(d, (x0 + a + b / 2, y0 + a / 2), (xr, y0 + a / 2), TURCOAZ, 6)
    text(d, (xr + 20, y0 + a / 2 - 40), "fâșie 50 × 3", 50, TURCOAZ, bold=True, ancora="lm")
    text(d, (xr + 20, y0 + a / 2 + 40), "150", 60, TURCOAZ, bold=True, ancora="lm")
    yb = y0 + a + b + 70
    text(d, (x0 + a / 2, yb), "fâșie 50 × 3 = 150", 50, TURCOAZ, bold=True)
    linie(d, (x0 + a + b / 2, y0 + a + b / 2), (xr, y0 + a + b + 60), ROZ, 6)
    text(d, (xr + 20, y0 + a + b + 60), "colț 3 × 3 = 9", 50, ROZ, bold=True, ancora="lm")
    # explicația din dreapta
    x = 2320
    randuri = [
        ("2500 = 25 de sute", MOV, 72),
        ("150 + 150 = 300", TURCOAZ, 72),
        ("adică încă 3 sute", TURCOAZ, 60),
        ("", MOV, 40),
        ("25 + 3 = 28 de sute", ROZ, 72),
        ("plus colțul, 9", ROZ, 60),
        ("", MOV, 40),
        ("53² = 2809", MOV, 110),
    ]
    y = 700
    for t, col, px in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=True, ancora="lm")
        y += int(px * 1.6)
    text(d, (1754, 2250), "La 47² fâșiile se taie din pătrat: 2500 − 300 + 9 = 2209.", 58, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


# 4. Fișa copilului

EXERCITII_FISA = [54, 46, 58, 43, 61, 38, 505, 492]


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 170), "Pătratul lângă 50", 100, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 440), "1. Cât de departe e de 50 (sau de 500)? Scrie + dacă e peste, − dacă e sub.", 44, MOV, ancora="lm")
    text(d, (160, 515), "2. Stânga: 25 plus sau minus distanța (lângă 500: 250).", 44, MOV, ancora="lm")
    text(d, (160, 590), "3. Dreapta: distanța la pătrat, cu două cifre (lângă 500: cu trei).", 44, MOV, ancora="lm")
    text(d, (160, 665), "    Dacă dreapta iese mai lungă, prima cifră trece în stânga.", 44, MOV, ancora="lm")
    y = 800
    coloane = ((330, "pătratul"), (760, "departe"), (1180, "stânga"), (1600, "dreapta"), (2050, "rezultatul"))
    for x, t in coloane:
        text(d, (x, y), t, 44, GRI, bold=True)
    y = 880
    for n in EXERCITII_FISA:
        text(d, (330, y + 70), f"{n}²", 80, MOV, bold=True)
        dreptunghi(d, (600, y), (920, y + 140), MOV, None, 5, 20)
        dreptunghi(d, (1010, y), (1350, y + 140), ROZ, None, 7, 20)
        dreptunghi(d, (1430, y), (1770, y + 140), TURCOAZ, None, 7, 20)
        dreptunghi(d, (1830, y), (2320, y + 140), MOV, None, 5, 20)
        y += 180
    # ajutorul: pătratele de care e nevoie
    y = 2400
    dreptunghi(d, (160, y - 80), (2320, 3360), GRI, None, 5, 30)
    text(d, (1240, y), "Ajutor: pătratele de care ai nevoie", 48, MOV, bold=True)
    for i, k in enumerate(list(range(1, 10)) + list(range(11, 20))):
        col, rand = i // 6, i % 6
        text(d, (300 + col * 700, y + 110 + rand * 138), f"{k} × {k} = {k * k}", 58, MOV, ancora="lm")
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "4.06 - "
    salveaza([scara()], IESIRE / (n + "1 Patratele de langa 50"))
    salveaza([regula()], IESIRE / (n + "2 Regula, 53, 47, 63 si 503 la patrat"))
    salveaza([patratul_taiat()], IESIRE / (n + "3 Patratul taiat, 53 ori 53"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, patratul langa 50"))
    usor = [k for k in range(41, 60) if k != 50]
    greu = list(range(31, 40)) + list(range(61, 70))
    salveaza(cartonase(usor, 300, MOV) + cartonase(greu, 300, ROZ),
             IESIRE / (n + "5 Cartonase pentru jocul Cine e patratul meu"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
