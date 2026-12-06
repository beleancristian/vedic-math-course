"""Materialele de printat pentru ghidul 4.07 - Pătratul general prin duplex.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_4_07.py``.
Scrie în `Ghiduri de predare/Treapta 4/4.07 - Patratul general prin duplex/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 4"
          / "4.07 - Patratul general prin duplex" / "Materiale")


def duplex(cifre):
    """Duplexul unui grup de cifre: marginile de două ori, mijlocul (dacă e) la pătrat."""
    n = len(cifre)
    s = sum(2 * cifre[i] * cifre[n - 1 - i] for i in range(n // 2))
    return s + (cifre[n // 2] ** 2 if n % 2 else 0)


def pasi(x):
    """Pașii pătratului prin duplex, de la stânga: (primul indice, grupul de cifre, duplexul, numărul din minte)."""
    c = [int(k) for k in str(x)]
    n, minte, rez = len(c), 0, []
    for k in range(2 * n - 1):
        lo, hi = max(0, k - n + 1), min(k, n - 1)
        g = c[lo:hi + 1]
        minte = minte * 10 + duplex(g)
        rez.append((lo, "".join(map(str, g)), duplex(g), minte))
    assert minte == x * x
    return rez


def sageata(d, a, b, culoare, grosime=14, varf=50):
    """Săgeată orizontală de la a la b (b la dreapta lui a)."""
    linie(d, a, (b[0] - varf, b[1]), culoare, grosime)
    d.polygon([((b[0] - varf) * S, (b[1] - varf * 0.7) * S), (b[0] * S, b[1] * S),
               ((b[0] - varf) * S, (b[1] + varf * 0.7) * S)], fill=culoare)


def arc_sus(d, x1, x2, y, inalt, culoare, grosime=12):
    """Un arc deasupra cifrelor, de la x1 la x2: leagă cifrele care se înmulțesc între ele."""
    d.arc([x1 * S, (y - inalt) * S, x2 * S, (y + inalt) * S], 180, 360, fill=culoare, width=int(grosime * S))


# ---------------------------------------------------------------- 1. cuvântul nou

def duplexul_cuvant_nou():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Duplexul, un cuvânt nou", 120, MOV, bold=True)
    text(d, (1754, 300), "Îl învățăm întâi singur, înainte de pătrate", 62, GRI)
    # stânga: o cifră
    dreptunghi(d, (170, 440), (1690, 1900), ROZ, None, 8, 40)
    text(d, (930, 550), "O cifră", 80, ROZ, bold=True)
    text(d, (930, 650), "duplexul e pătratul ei", 56, GRI)
    text(d, (930, 1010), "4", 300, ROZ, bold=True)
    arc_sus(d, 850, 1010, 830, 110, ROZ)  # bucla: cifra cu ea însăși
    text(d, (930, 1400), "4 × 4 = 16", 110, MOV, bold=True)
    text(d, (930, 1640), "duplexul lui 4 e 16", 70, ROZ, bold=True)
    # dreapta: două cifre
    dreptunghi(d, (1818, 440), (3338, 1900), PORTOCALIU, None, 8, 40)
    text(d, (2578, 550), "Două cifre", 80, PORTOCALIU, bold=True)
    text(d, (2578, 650), "duplexul e dublul produsului", 56, GRI)
    text(d, (2468, 1010), "3", 300, PORTOCALIU, bold=True)
    text(d, (2688, 1010), "4", 300, PORTOCALIU, bold=True)
    arc_sus(d, 2468, 2688, 850, 120, PORTOCALIU)
    text(d, (2578, 1400), "2 × 3 × 4 = 24", 110, MOV, bold=True)
    text(d, (2578, 1640), "duplexul lui 34 e 24", 70, PORTOCALIU, bold=True)
    text(d, (1754, 2080), "De ce dublul? La 34 × 34, crucea e 3 × 4 + 4 × 3: două produse gemene.", 64, MOV, bold=True)
    text(d, (1754, 2200), "12 + 12 = 24, adică de două ori 3 × 4.", 64, GRI)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 2. 34² pe pași

PASI2 = [("1. Duplexul lui 3", ROZ), ("2. Duplexul lui 34", PORTOCALIU), ("3. Duplexul lui 4", TURCOAZ)]


def schema(d, cx, y_sus, sus, jos, pas, col, px=170):
    """Cele două numere unul sub altul, cu liniile pasului (0 stânga, 1 cruce, 2 dreapta)."""
    dx, dy = 140, 380
    xs = (cx - dx, cx + dx)
    active = {0: [(0, 0)], 1: [(0, 1), (1, 0)], 2: [(1, 1)]}[pas]
    folosite = {i for i, _ in active} | {j for _, j in active}
    for i in range(2):
        text(d, (xs[i], y_sus), sus[i], px, col if i in folosite else GRI, bold=True)
        text(d, (xs[i], y_sus + dy), jos[i], px, col if i in folosite else GRI, bold=True)
    for i, j in active:
        a = (xs[i], y_sus + 110)
        b = (xs[j], y_sus + dy - 110)
        if i != j:  # în cruce: liniile pleacă de lângă cifre, ca să nu le acopere
            a = (xs[i] + (40 if j > i else -40), y_sus + 100)
            b = (xs[j] + (-40 if j > i else 40), y_sus + dy - 100)
        linie(d, a, b, col, 18)


def patratul_34():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "34²: numărul din minte crește", 116, MOV, bold=True)
    text(d, (1754, 300), "La fiecare pas: ce am, ori 10, plus duplexul nou", 62, GRI)
    panouri = [
        (640, [("3 × 3 = 9", 80)], "9"),
        (1754, [("3 × 4 + 4 × 3 = 24", 66), ("9 × 10 + 24 = 114", 72)], "114"),
        (2868, [("4 × 4 = 16", 80), ("114 × 10 + 16 = 1156", 68)], "1156"),
    ]
    for k, (cx, randuri, minte) in enumerate(panouri):
        titlu, col = PASI2[k]
        dreptunghi(d, (cx - 490, 470), (cx + 490, 2060), col, None, 8, 40)
        text(d, (cx, 570), titlu, 68, col, bold=True)
        schema(d, cx, 820, "34", "34", k, col)
        y = 1420
        for t, px in randuri:
            text(d, (cx, y), t, px, MOV, bold=True)
            y += int(px * 1.5)
        text(d, (cx, 1760), "în minte:", 54, GRI)
        text(d, (cx, 1900), minte, 120, col, bold=True)
    for x in (1140, 2254):
        sageata(d, (x, 1900), (x + 114, 1900), MOV, 12, 40)
    text(d, (1754, 2230), "34² = 1156", 110, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 3. 213², cinci duplexuri

CUL5 = [ROZ, PORTOCALIU, VERDE, TURCOAZ, MOV]
CALCUL213 = [
    ["2 × 2 = 4"],
    ["2 × 2 × 1 = 4"],
    ["marginile: 2 × 2 × 3 = 12", "mijlocul: 1 × 1 = 1", "12 + 1 = 13"],
    ["2 × 1 × 3 = 6"],
    ["3 × 3 = 9"],
]


def patratul_213():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "213²: cinci duplexuri, de la stânga", 110, MOV, bold=True)
    text(d, (1754, 285), "La fiecare pas: ce am, ori 10, plus duplexul nou", 60, GRI)
    lat, spatiu = 640, 27
    x0 = (3508 - 5 * lat - 4 * spatiu) / 2
    for k, (lo, grup, dup, minte) in enumerate(pasi(213)):
        col = CUL5[k]
        x = x0 + k * (lat + spatiu)
        cx = x + lat / 2
        dreptunghi(d, (x, 400), (x + lat, 2130), col, None, 8, 36)
        text(d, (cx, 480), f"Pasul {k + 1}", 56, col, bold=True)
        # cele trei cifre; cele folosite la pas sunt colorate, restul gri
        for i, cifra in enumerate("213"):
            activ = lo <= i < lo + len(grup)
            text(d, (cx + (i - 1) * 150, 680), cifra, 170, col if activ else GRI_DESCHIS, bold=True)
        text(d, (cx, 860), f"duplexul lui {grup}", 50, GRI)
        y = 1000
        for t in CALCUL213[k]:
            text(d, (cx, y), t, 44 if len(t) > 16 else 54, MOV, bold=True)
            y += 80
        text(d, (cx, 1330), str(dup), 130, col, bold=True)
        if k:
            text(d, (cx, 1560), f"{pasi(213)[k - 1][3]} × 10 + {dup}", 54, MOV, bold=True)
        text(d, (cx, 1760), "în minte:", 50, GRI)
        text(d, (cx, 1920), str(minte), 110 if minte < 10000 else 100, col, bold=True)
    text(d, (1754, 2260), "213² = 45369", 104, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 4. fișa copilului

FISA2 = [34, 21, 32, 62, 67, 83]
FISA3 = [121, 132, 231]


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Pătratul prin duplex", 104, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 58, MOV, ancora="lm")
    text(d, (160, 430), "Scrie în căsuțe numărul din minte după fiecare duplex.", 50, MOV, ancora="lm")
    text(d, (160, 505), "Sub căsuță scrie cifrele din care faci duplexul.", 50, MOV, ancora="lm")
    text(d, (160, 580), "La fiecare pas: ce am, ori 10, plus duplexul nou.", 50, MOV, ancora="lm")
    y = 700
    for r, x in enumerate(FISA2):
        model = r == 0
        if model:
            text(d, (160, y - 20), "Model:", 42, GRI, bold=True, ancora="lm")
        if r == 1:
            linie(d, (160, y - 40), (2320, y - 40), GRI_DESCHIS, 4)
        text(d, (200, y + 88), f"{x}²", 110, MOV, bold=True, ancora="lm")
        for k, (lo, grup, dup, minte) in enumerate(pasi(x)):
            bx = 700 + k * 560
            dreptunghi(d, (bx, y + 10), (bx + 440, y + 165), GRI if model else MOV, None, 6, 24)
            if model:
                text(d, (bx + 220, y + 88), str(minte), 86, GRI, bold=True)
                text(d, (bx + 220, y + 210), grup, 44, GRI, bold=True)
            else:
                text(d, (bx + 220, y + 212), "_____", 40, GRI_DESCHIS)
            if k < 2:
                sageata(d, (bx + 455, y + 88), (bx + 545, y + 88), GRI, 8, 28)
        y += 285
    y += 30
    text(d, (160, y), "Trei cifre: cinci duplexuri", 58, MOV, bold=True, ancora="lm")
    y += 90
    for x in FISA3:
        text(d, (200, y + 80), f"{x}²", 90, MOV, bold=True, ancora="lm")
        for k in range(5):
            bx = 590 + k * 350
            dreptunghi(d, (bx, y + 10), (bx + 300, y + 150), MOV, None, 6, 22)
            text(d, (bx + 150, y + 195), "____", 36, GRI_DESCHIS)
        y += 265
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "4.07 - "
    salveaza([duplexul_cuvant_nou()], IESIRE / (n + "1 Duplexul, un cuvant nou"))
    salveaza([patratul_34()], IESIRE / (n + "2 Numarul din minte creste, 34 la patrat"))
    salveaza([patratul_213()], IESIRE / (n + "3 Cinci duplexuri, 213 la patrat"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, patratul prin duplex"))
    for x in FISA2 + FISA3:
        print(x, x * x, [(g, dup, m) for _, g, dup, m in pasi(x)])
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
