"""Materialele de printat pentru ghidul 2.08 - La mijloc (Folosind valoarea medie).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_08.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.08 - La mijloc/Materiale/`.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ,
                   cartonase, cerc, dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 2" / "2.08 - La mijloc" / "Materiale"


def sageata(d, a, b, col, grosime=14, varf=60):
    linie(d, a, b, col, grosime)
    ung = math.atan2(b[1] - a[1], b[0] - a[0])
    p1 = (b[0] - varf * math.cos(ung - 0.45), b[1] - varf * math.sin(ung - 0.45))
    p2 = (b[0] - varf * math.cos(ung + 0.45), b[1] - varf * math.sin(ung + 0.45))
    d.polygon([(b[0] * S, b[1] * S), (p1[0] * S, p1[1] * S), (p2[0] * S, p2[1] * S)], fill=col)


def punctat(d, a, b, col, grosime=8, bucata=36, gol=24):
    """Linie întreruptă (orizontală sau verticală): linia pe care se taie."""
    lung = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / lung, (b[1] - a[1]) / lung
    t = 0
    while t < lung:
        t2 = min(t + bucata, lung)
        linie(d, (a[0] + ux * t, a[1] + uy * t), (a[0] + ux * t2, a[1] + uy * t2), col, grosime)
        t = t2 + gol


def grila(d, x0, y0, col, rand, c, umplere, linii=GRI, grosime=3):
    """Un dreptunghi de col × rand pătrățele, fiecare de latură c."""
    d.rectangle([x0 * S, y0 * S, (x0 + col * c) * S, (y0 + rand * c) * S], fill=umplere)
    for i in range(col + 1):
        linie(d, (x0 + i * c, y0), (x0 + i * c, y0 + rand * c), linii, grosime)
    for j in range(rand + 1):
        linie(d, (x0, y0 + j * c), (x0 + col * c, y0 + j * c), linii, grosime)


def x_in_patratel(d, x, y, c, col, grosime=4, marg=0.22):
    m = c * marg
    linie(d, (x + m, y + m), (x + c - m, y + c - m), col, grosime)
    linie(d, (x + c - m, y + m), (x + m, y + c - m), col, grosime)


# 1. Linia numerelor: 47 și 53, la câte 3 pași de 50

def la_mijloc():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "47 × 53: la mijloc stă 50", 120, MOV, bold=True)
    text(d, (1754, 300), "Amândouă numerele sunt la 3 pași de 50", 64, GRI)
    x_st, pas, y = 404, 135, 800

    def x_de(n):
        return x_st + (n - 40) * pas

    linie(d, (x_de(40) - 60, y), (x_de(60) + 60, y), MOV, 10)
    for n in range(40, 61):
        linie(d, (x_de(n), y - 30), (x_de(n), y + 30), MOV, 6)
        if n in (47, 53):
            cerc(d, (x_de(n), y + 110), 62, ROZ, ROZ, 4)
            text(d, (x_de(n), y + 110), str(n), 60, ALB, bold=True)
        elif n == 50:
            cerc(d, (x_de(n), y + 110), 62, MOV, MOV, 4)
            text(d, (x_de(n), y + 110), str(n), 60, ALB, bold=True)
        else:
            text(d, (x_de(n), y + 110), str(n), 48, GRI)
    # acoladele de deasupra: câte 3 pași de fiecare parte
    ya = y - 120
    for a, b in ((47, 50), (50, 53)):
        linie(d, (x_de(a), ya), (x_de(b), ya), TURCOAZ, 12)
        linie(d, (x_de(a), ya - 30), (x_de(a), ya + 30), TURCOAZ, 12)
        linie(d, (x_de(b), ya - 30), (x_de(b), ya + 30), TURCOAZ, 12)
        text(d, ((x_de(a) + x_de(b)) / 2, ya - 80), "3 pași", 64, TURCOAZ, bold=True)
    # pașii metodei, pe două coloane
    randuri = [
        ("1. Mijlocul:", "50", MOV),
        ("2. Distanța:", "3", TURCOAZ),
        ("3. Pătratul mijlocului:", "50 × 50 = 2500", MOV),
        ("4. Pătratul distanței:", "3 × 3 = 9", TURCOAZ),
        ("5. Scazi:", "2500 − 9 = 2491", ROZ),
    ]
    for i, (mic, mare, col) in enumerate(randuri):
        x = 380 if i < 3 else 1980
        yy = 1180 + (i % 3) * 330
        text(d, (x, yy), mic, 60, GRI, ancora="lm")
        text(d, (x, yy + 115), mare, 100, col, bold=True, ancora="lm")
    text(d, (1980, 1180 + 2 * 330), "Rezultatul iese mereu", 60, GRI, ancora="lm")
    text(d, (1980, 1180 + 2 * 330 + 90), "puțin sub 2500.", 60, GRI, ancora="lm")
    subsol(d, 3508, 2480)
    return img


# 2. Pătratul din care tai un colț, pe ecran

def colt_taiat():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Pătratul din care tai un colț", 120, MOV, bold=True)
    text(d, (1754, 300), "Tai colțul de 3 pe 3, apoi muți fâșia de sus în dreapta", 64, GRI)
    c = 100
    # stânga: pătratul de 10 pe 10, cu colțul de 3 pe 3 tăiat
    ax, ay = 330, 700
    grila(d, ax, ay + 3 * c, 10, 7, c, GRI_DESCHIS)             # dreptunghiul de jos, 7 pe 10
    grila(d, ax, ay, 7, 3, c, PORTOCALIU, ALB, 4)              # fâșia de sus, 3 pe 7
    for i in range(3):                                         # colțul tăiat
        for j in range(3):
            x_in_patratel(d, ax + (7 + i) * c, ay + j * c, c, ROZ, 6)
    punctat(d, (ax + 7 * c, ay), (ax + 10 * c, ay), ROZ, 8)
    punctat(d, (ax + 10 * c, ay), (ax + 10 * c, ay + 3 * c), ROZ, 8)
    linie(d, (ax + 7 * c, ay), (ax + 7 * c, ay + 3 * c), MOV, 10)
    linie(d, (ax + 7 * c, ay + 3 * c), (ax + 10 * c, ay + 3 * c), MOV, 10)
    d.rectangle([ax * S, ay * S, (ax + 7 * c) * S, (ay + 3 * c) * S], outline=MOV, width=10 * S)
    d.rectangle([ax * S, (ay + 3 * c) * S, (ax + 10 * c) * S, (ay + 10 * c) * S], outline=MOV, width=10 * S)
    text(d, (ax + 3.5 * c, ay - 60), "7", 64, PORTOCALIU, bold=True)
    text(d, (ax + 8.5 * c, ay - 60), "3", 64, ROZ, bold=True)
    text(d, (ax - 60, ay + 1.5 * c), "3", 64, PORTOCALIU, bold=True)
    text(d, (ax - 60, ay + 6.5 * c), "7", 64, MOV, bold=True)
    text(d, (ax + 5 * c, ay + 10 * c + 70), "10", 64, MOV, bold=True)
    text(d, (ax + 5 * c, ay + 10 * c + 250), "10 × 10 − 3 × 3 = 91", 84, MOV, bold=True)
    text(d, (ax + 5 * c, ay + 10 * c + 360), "100 de pătrățele, minus colțul de 9", 52, GRI)
    # săgeata: fâșia se mută
    sageata(d, (ax + 10 * c + 90, ay + 150), (1830, ay + 3 * c + 180), PORTOCALIU, 14, 70)
    text(d, (1640, ay + 40), "o întorci", 52, PORTOCALIU, bold=True)
    text(d, (1640, ay + 110), "și o lipești", 52, PORTOCALIU, bold=True)
    # dreapta: dreptunghiul de 7 pe 13
    bx, by = 1880, ay + 3 * c
    grila(d, bx, by, 10, 7, c, GRI_DESCHIS)
    grila(d, bx + 10 * c, by, 3, 7, c, PORTOCALIU, ALB, 4)
    d.rectangle([bx * S, by * S, (bx + 10 * c) * S, (by + 7 * c) * S], outline=MOV, width=10 * S)
    d.rectangle([(bx + 10 * c) * S, by * S, (bx + 13 * c) * S, (by + 7 * c) * S], outline=MOV, width=10 * S)
    text(d, (bx + 6.5 * c, by - 60), "13", 64, MOV, bold=True)
    text(d, (bx - 60, by + 3.5 * c), "7", 64, MOV, bold=True)
    text(d, (bx + 5 * c, by + 7 * c + 70), "10", 64, MOV, bold=True)
    text(d, (bx + 11.5 * c, by + 7 * c + 70), "3", 64, PORTOCALIU, bold=True)
    text(d, (bx + 6.5 * c, ay + 10 * c + 250), "7 × 13 = 91", 84, MOV, bold=True)
    text(d, (bx + 6.5 * c, ay + 10 * c + 360), "aceleași pătrățele, altă formă", 52, GRI)
    text(d, (1754, 2250), "La fel: 47 × 53 = 50 × 50 − 3 × 3 = 2491", 72, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


# 3. Fișa de tăiat: două pătrate de 10 pe 10, cu pătrățele de 1 cm

def fisa_de_taiat():
    img, d = pagina(A4_PORT)
    text(d, (1240, 170), "Pătratul din care tai un colț", 100, MOV, bold=True)
    text(d, (140, 300), "Numele: ______________________", 56, MOV, ancora="lm")
    text(d, (140, 400), "1. Decupează pătratul pe linia groasă. 2. Taie colțul cu X.", 46, MOV, ancora="lm")
    text(d, (140, 470), "3. Taie pe linia punctată, întoarce fâșia și lipește-o în dreapta.", 46, MOV, ancora="lm")
    c = 118  # 1 cm la 300 dpi
    for y0, k in ((620, 3), (2030, 2)):
        x0 = 140
        grila(d, x0, y0, 10, 10, c, ALB, GRI, 3)
        for i in range(k):
            for j in range(k):
                x_in_patratel(d, x0 + (10 - k + i) * c, y0 + j * c, c, MOV, 5)
        punctat(d, (x0, y0 + k * c), (x0 + 10 * c, y0 + k * c), MOV, 8)
        punctat(d, (x0 + (10 - k) * c, y0), (x0 + (10 - k) * c, y0 + k * c), MOV, 8)
        d.rectangle([x0 * S, y0 * S, (x0 + 10 * c) * S, (y0 + 10 * c) * S], outline=MOV, width=12 * S)
        tx, ty = x0 + 10 * c + 110, y0 + 90
        randuri = [
            f"Colțul cu X: {k} × {k} = ____",
            "Au rămas: 100 − ____ = ____",
            "Dreptunghiul nou:",
            "____ × ____ = ____",
        ]
        for i, r in enumerate(randuri):
            text(d, (tx, ty + i * 150), r, 50, MOV, ancora="lm")
    subsol(d, 2480, 3508)
    return img


# 4. Fișa copilului: exerciții cu mijlocul

FISA = [(47, 53), (29, 31), (48, 52), (19, 21), (56, 64), (71, 69), (35, 45), (94, 86), (27, 33)]


def celula(d, x0, y0, a, b, model=False):
    lat, inalt = 700, 860
    dreptunghi(d, (x0, y0), (x0 + lat, y0 + inalt), MOV if model else GRI, None, 8 if model else 5, 30)
    text(d, (x0 + lat / 2, y0 + 110), f"{a} × {b}", 100, MOV, bold=True)
    m, dist = (a + b) // 2, abs(a - b) // 2
    casute = {
        "mijlocul": (x0 + 420, y0 + 270),
        "distanța": (x0 + 420, y0 + 420),
    }
    for eticheta, (cx, cy) in casute.items():
        text(d, (x0 + 40, cy), eticheta, 46, GRI, ancora="lm")
        dreptunghi(d, (cx - 130, cy - 60), (cx + 200, cy + 60), GRI, None, 4, 18)
    # rândul scăderii
    yr = y0 + 590
    dreptunghi(d, (x0 + 40, yr - 60), (x0 + 320, yr + 60), GRI, None, 4, 18)
    text(d, (x0 + 360, yr), "−", 80, MOV, bold=True)
    dreptunghi(d, (x0 + 400, yr - 60), (x0 + 620, yr + 60), GRI, None, 4, 18)
    ye = y0 + 750
    text(d, (x0 + 80, ye), "=", 80, MOV, bold=True)
    dreptunghi(d, (x0 + 150, ye - 65), (x0 + 620, ye + 65), GRI, None, 4, 18)
    if model:
        text(d, (x0 + 455, y0 + 270), str(m), 70, MOV, bold=True)
        text(d, (x0 + 455, y0 + 420), str(dist), 70, MOV, bold=True)
        text(d, (x0 + 180, yr), str(m * m), 70, MOV, bold=True)
        text(d, (x0 + 510, yr), str(dist * dist), 70, MOV, bold=True)
        text(d, (x0 + 385, ye), str(a * b), 80, MOV, bold=True)
        text(d, (x0 + 10, y0 - 40), "Model:", 44, MOV, bold=True, ancora="lm")


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "La mijloc", 110, MOV, bold=True)
    text(d, (140, 330), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (140, 450), "1. Mijlocul: numărul care stă la fel de departe de amândouă.", 46, MOV, ancora="lm")
    text(d, (140, 520), "2. Distanța: câți pași sunt de la mijloc la fiecare număr.", 46, MOV, ancora="lm")
    text(d, (140, 590), "3. Pătratul mijlocului minus pătratul distanței.", 46, MOV, ancora="lm")
    for i, (a, b) in enumerate(FISA):
        x0 = 140 + (i % 3) * 760
        y0 = 720 + (i // 3) * 900
        celula(d, x0, y0, a, b, model=(i == 0))
    subsol(d, 2480, 3508)
    return img


# 5. Pătratele din 5 în 5, pentru copilul care se blochează

def patratele():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Pătratele din 5 în 5", 120, MOV, bold=True)
    text(d, (1754, 300), "Zecile rotunde: pătratul cifrei, cu două zerouri. Cele terminate în 5: cifra ori următoarea, apoi 25.", 50, GRI)
    for i, n in enumerate(range(20, 100, 5)):
        x = 250 + (i % 4) * 800
        y = 560 + (i // 4) * 420
        col = MOV if n % 10 == 0 else TURCOAZ
        dreptunghi(d, (x, y), (x + 700, y + 320), col, None, 6, 30)
        text(d, (x + 350, y + 160), f"{n} × {n} = {n * n}", 78, col, bold=True)
    subsol(d, 3508, 2480)
    return img


if __name__ == "__main__":
    for a, b in FISA:  # răspunsurile fișei, calculate cu metoda și comparate cu produsul
        m, dist = (a + b) // 2, abs(a - b) // 2
        assert (a + b) % 2 == 0 and m % 10 == 0 and m * m - dist * dist == a * b, (a, b)
        print(f"{a} × {b} = {a * b} ({m * m} − {dist * dist})")
    assert 7 * 13 == 10 * 10 - 3 * 3 and 8 * 12 == 10 * 10 - 2 * 2 and 47 * 53 == 2500 - 9
    n = "2.08 - "
    salveaza([la_mijloc()], IESIRE / (n + "1 47 ori 53, la mijloc sta 50"))
    salveaza([colt_taiat()], IESIRE / (n + "2 Patratul din care tai un colt"))
    salveaza([fisa_de_taiat()], IESIRE / (n + "3 Fisa de taiat, patratul cu coltul lipsa"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, la mijloc"))
    salveaza([patratele()], IESIRE / (n + "5 Patratele din 5 in 5"))
    salveaza(cartonase(list(range(20, 80)), 240, MOV), IESIRE / (n + "6 Cartonase pentru jocul Franghia mijlocului"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
