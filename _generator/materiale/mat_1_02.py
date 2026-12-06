"""Materialele de printat pentru ghidul 1.02 - Vecinii rotunzi.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_1_02.py``.
Scrie în `Ghiduri de predare/Treapta 1/1.02 - Vecinii rotunzi/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, ROZ, S, TURCOAZ,
                   abac, cartonase, cerc, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 1"
          / "1.02 - Vecinii rotunzi" / "Materiale")


def axa(d, y, start, stop, pas, x0=500, x1=3000):
    """Linia numerelor de la start la stop, cu gradații din pas în pas. Capetele sunt scrise mare."""
    X = lambda n: x0 + (n - start) * (x1 - x0) / (stop - start)
    linie(d, (x0 - 60, y), (x1 + 60, y), MOV, 8)
    for n in range(start, stop + 1, pas):
        capat = n in (start, stop)
        linie(d, (X(n), y - (40 if capat else 22)), (X(n), y + (40 if capat else 22)), MOV, 10 if capat else 5)
    for n in (start, stop):
        text(d, (X(n), y + 110), str(n), 90, MOV, bold=True)
    return X


def arc(d, xa, xb, y, h, col, sageata=False, grosime=14, varf=10):
    """Arc deasupra liniei, de la xa la xb; cu sageata=True are vârful în xb, la `varf` deasupra liniei."""
    st, dr = min(xa, xb), max(xa, xb)
    d.arc([st * S, (y - h) * S, dr * S, (y + h) * S], 180, 360, fill=col, width=int(grosime * S))
    if sageata:
        d.polygon([((xb - 30) * S, (y - varf - 60) * S), ((xb + 30) * S, (y - varf - 60) * S), (xb * S, (y - varf) * S)], fill=col)


def sageata_jos(d, x, y1, y2, col):
    linie(d, (x, y1), (x, y2 - 50), col, 14)
    d.polygon([((x - 40) * S, (y2 - 70) * S), ((x + 40) * S, (y2 - 70) * S), (x * S, y2 * S)], fill=col)


def vecinii(titlu, numar, jos, sus, pas, peste, sub, rand1, rand2, caseta):
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), titlu, 120, MOV, bold=True)
    text(d, (1754, 300), "Cu cât e peste vecinul de jos, cu cât e sub vecinul de sus", 60, GRI)
    y = 1150
    X = axa(d, y, jos, sus, pas)
    arc(d, X(jos), X(numar), y, 460, TURCOAZ)
    text(d, ((X(jos) + X(numar)) / 2, y - 530), peste, 76, TURCOAZ, bold=True)
    arc(d, X(numar), X(sus), y, 230, ROZ)
    text(d, ((X(numar) + X(sus)) / 2, y - 300), sub, 76, ROZ, bold=True)
    cerc(d, (X(numar), y), 34, MOV, MOV)
    text(d, (X(numar), y + 120), str(numar), 110, MOV, bold=True)
    text(d, (1100, 1560), rand1, 110, TURCOAZ, bold=True)
    text(d, (2400, 1560), rand2, 110, ROZ, bold=True)
    dreptunghi(d, (450, 1800), (3058, 2230), GRI_DESCHIS, GRI_DESCHIS, 4, 40)
    for i, t in enumerate(caseta):
        text(d, (1754, 1910 + i * 115), t, 68, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def bila_de_5():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Bila de 5 arată vecinul mai apropiat", 110, MOV, bold=True)
    xs = (214, 1374, 2534)
    cazuri = [((3, 2), "32", "fără bila de 5", "mai aproape de 30"),
              ((3, 5), "35", "doar bila de 5", "fix la mijloc"),
              ((3, 8), "38", "bila de 5 și încă ceva", "mai aproape de 40")]
    for x0, (cifre, et, r1, r2) in zip(xs, cazuri):
        abac(d, x0, 330, cifre, et, goala=1)
        text(d, (x0 + 380, 1900), r1, 58, MOV)
        text(d, (x0 + 380, 1990), r2, 64, ROZ, bold=True)
    text(d, (1754, 2200), "Unitățile 6, 7, 8, 9 trag în sus. Unitățile 1, 2, 3, 4 trag în jos.", 66, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def completarea():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Întâi până la zecea rotundă, apoi restul", 110, MOV, bold=True)
    # 38 + 5 pe linia numerelor
    y = 860
    text(d, (330, y - 30), "38 + 5", 100, MOV, bold=True)
    x0, x1, start, stop = 800, 3200, 35, 45
    X = lambda n: x0 + (n - start) * (x1 - x0) / (stop - start)
    linie(d, (x0 - 40, y), (x1 + 40, y), MOV, 8)
    for n in range(start, stop + 1):
        rotund = n % 10 == 0
        linie(d, (X(n), y - (34 if rotund else 18)), (X(n), y + (34 if rotund else 18)), MOV, 9 if rotund else 5)
        if n not in (38, 43):
            text(d, (X(n), y + 80), str(n), 60 if rotund else 44, MOV if rotund else GRI, bold=rotund)
    arc(d, X(38) + 10, X(40) - 22, y, 190, TURCOAZ, sageata=True, varf=40)
    text(d, (X(39), y - 260), "+ 2", 80, TURCOAZ, bold=True)
    arc(d, X(40) + 22, X(43) - 10, y, 270, ROZ, sageata=True, varf=40)
    text(d, (X(41.5), y - 340), "+ 3", 80, ROZ, bold=True)
    cerc(d, (X(38), y), 24, MOV, MOV)
    cerc(d, (X(43), y), 28, ROZ, ROZ)
    text(d, (X(38), y + 90), "38", 64, MOV, bold=True)
    text(d, (X(43), y + 90), "43", 64, ROZ, bold=True)
    text(d, (2000, y + 250), "5 = 2 + 3, deci 38 + 5 = 40 + 3 = 43", 76, MOV, bold=True)
    linie(d, (400, 1330), (3108, 1330), GRI_DESCHIS, 6)
    # 37 + 47: 3 trec de la 47 la 37
    ya, yb = 1540, 1960
    text(d, (1250, ya), "37", 150, MOV, bold=True)
    text(d, (1600, ya), "+", 150, MOV, bold=True)
    text(d, (1950, ya), "47", 150, MOV, bold=True)
    sageata_jos(d, 1250, ya + 110, yb - 110, TURCOAZ)
    sageata_jos(d, 1950, ya + 110, yb - 110, ROZ)
    text(d, (1100, (ya + yb) / 2), "+ 3", 80, TURCOAZ, bold=True, ancora="rm")
    text(d, (2100, (ya + yb) / 2), "− 3", 80, ROZ, bold=True, ancora="lm")
    text(d, (1250, yb), "40", 150, TURCOAZ, bold=True)
    text(d, (1600, yb), "+", 150, MOV, bold=True)
    text(d, (1950, yb), "44", 150, ROZ, bold=True)
    text(d, (2250, yb), "= 84", 150, MOV, bold=True, ancora="lm")
    text(d, (1754, 2230), "Lui 37 îi dau 3 din 47. Suma rămâne aceeași.", 66, GRI)
    subsol(d, 3508, 2480)
    return img


def rand(d, x, y, bucati, px=64):
    """Un rând de fișă: textele se scriu, None devine o linie goală de completat."""
    f = font(px)
    for b in bucati:
        if b is None:
            linie(d, (x + 10, y + 34), (x + 190, y + 34), MOV, 4)
            x += 200
        else:
            text(d, (x, y), b, px, MOV, ancora="lm")
            x += f.getlength(b) / S


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Vecinii rotunzi", 100, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 58, MOV, ancora="lm")
    text(d, (160, 450), "1. Completează tabelul. Primul rând e făcut.", 58, MOV, bold=True, ancora="lm")
    coloane = [("numărul", ""), ("vecinul", "de jos"), ("cu cât", "e peste"), ("vecinul", "de sus"),
               ("cu cât", "e sub"), ("cel mai", "aproape")]
    x0, lat, y0, h = 160, 360, 530, 110
    for i, (a, b) in enumerate(coloane):
        cx = x0 + i * lat + lat / 2
        text(d, (cx, y0 + 45), a, 46, MOV, bold=True)
        text(d, (cx, y0 + 100), b, 46, MOV, bold=True)
    numere = [37, 82, 19, 64, 45, 91, 368, 721, 546, 4736]
    yt = y0 + 150
    linie(d, (x0, yt), (x0 + 6 * lat, yt), MOV, 5)
    for r, n in enumerate(numere):
        y = yt + r * h
        text(d, (x0 + lat / 2, y + h / 2), str(n), 60, MOV, bold=True)
        if r == 0:
            for i, v in enumerate(("30", "7", "40", "3", "40"), 1):
                text(d, (x0 + i * lat + lat / 2, y + h / 2), v, 60, GRI, bold=True)
        linie(d, (x0, y + h), (x0 + 6 * lat, y + h), GRI, 3)
    for i in range(1, 6):
        linie(d, (x0 + i * lat, y0), (x0 + i * lat, yt + len(numere) * h), GRI, 3)
    text(d, (160, 1920), "2. Întâi până la zecea rotundă, apoi restul.", 58, MOV, bold=True, ancora="lm")
    for i, (a, b, rotund) in enumerate([(38, 5, 40), (29, 7, 30), (37, 47, 40),
                                         (58, 26, 60), (196, 38, 200), (399, 45, 400)]):
        rand(d, 220, 2050 + i * 125, [f"{a} + {b} = {rotund} + ", None, " = ", None])
    text(d, (160, 2860), "3. Completezi sau aduni direct? Încercuiește, apoi calculează.", 58, MOV, bold=True, ancora="lm")
    for i, (a, b) in enumerate([(35, 44), (48, 36), (62, 25), (79, 14)]):
        y = 2980 + i * 110
        rand(d, 220, y, [f"{a} + {b} = ", None])
        text(d, (1450, y), "completez", 56, MOV)
        text(d, (1950, y), "direct", 56, MOV)
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "1.02 - "
    salveaza([vecinii("Vecinii rotunzi ai lui 37", 37, 30, 40, 1, "cu 7 peste 30", "cu 3 sub 40",
                      "37 = 30 + 7", "37 = 40 − 3",
                      ["7 + 3 = 10: de la 30 la 40 sunt zece pași.", "37 e mai aproape de 40."])],
             IESIRE / (n + "1 Vecinii rotunzi ai lui 37"))
    salveaza([bila_de_5()], IESIRE / (n + "2 Bila de 5 arata vecinul"))
    salveaza([completarea()], IESIRE / (n + "3 Intai pana la zecea rotunda"))
    salveaza([vecinii("Vecinii rotunzi ai lui 368", 368, 300, 400, 10, "cu 68 peste 300", "cu 32 sub 400",
                      "368 = 300 + 68", "368 = 400 − 32",
                      ["Până la 100: 6 din 9 dă 3, 8 din 10 dă 2. 68 + 32 = 100.", "368 e mai aproape de 400."])],
             IESIRE / (n + "4 Vecinii rotunzi ai lui 368"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, vecinii rotunzi"))
    zeci_si_sute = list(range(10, 101, 10)) + list(range(100, 1001, 100))
    doua_cifre = [37, 82, 65, 19, 41, 58, 93, 24, 76, 11, 88, 45, 63, 29, 52, 97, 14, 36, 71, 85]
    trei_cifre = [368, 912, 147, 583, 709, 251, 836, 494, 675, 128, 961, 332, 459, 787, 216, 603, 541, 874, 199, 425]
    salveaza(cartonase(zeci_si_sute, 170, MOV) + cartonase(doua_cifre, 240, ROZ) + cartonase(trei_cifre, 190, TURCOAZ),
             IESIRE / (n + "6 Cartonase pentru jocul Magnetul"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
