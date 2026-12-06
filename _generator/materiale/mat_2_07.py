"""Materialele de printat pentru ghidul 2.07 - Pătratul numerelor terminate în 5.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_07.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.07 - Patratul numerelor terminate in 5/Materiale/`.
"""
import itertools
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, ROZ, S, TURCOAZ,
                   cartonase, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 2" / "2.07 - Patratul numerelor terminate in 5" / "Materiale"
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
    d.polygon([(x2 * S, (y - 36) * S), ((x2 + 60) * S, y * S), (x2 * S, (y + 36) * S)], fill=col)


def exemplu(d, y, n, eticheta):
    """Un pătrat lucrat pe o bandă orizontală: numărul, partea din față, 25 și rezultatul lipit."""
    fata = n // 10
    rand_colorat(d, 640, y, [(str(fata), ROZ), ("5", TURCOAZ), ("²", MOV)], 200)
    text(d, (640, y + 180), eticheta, 54, MOV)
    sageata(d, 1150, 1300, y)
    dreptunghi(d, (1440, y - 150), (2200, y + 150), ROZ, None, 10, 36)
    text(d, (1820, y - 60), "în față, ori următorul", 46, GRI)
    text(d, (1820, y + 50), f"{fata} × {fata + 1} = {fata * (fata + 1)}", 90, ROZ, bold=True)
    dreptunghi(d, (2260, y - 150), (2700, y + 150), TURCOAZ, None, 10, 36)
    text(d, (2480, y - 60), "mereu", 46, GRI)
    text(d, (2480, y + 50), "25", 90, TURCOAZ, bold=True)
    rand_colorat(d, 3070, y, [(str(fata * (fata + 1)), ROZ), ("25", TURCOAZ)], 150)


def regula():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Pătratul numerelor terminate în 5", 116, MOV, bold=True)
    text(d, (1754, 300), "35² se citește „35 la pătrat” și înseamnă 35 × 35", 60, GRI)
    exemplu(d, 720, 35, "în fața lui 5 stă 3")
    linie(d, (300, 1250), (3208, 1250), GRI_DESCHIS, 6)
    exemplu(d, 1720, 115, "în fața lui 5 stă 11")
    text(d, (1754, 2200), "Ce stă în fața lui 5, ori următorul. Apoi lipești 25.", 68, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def tabelul():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Pătratele din 5 în 5", 120, MOV, bold=True)
    text(d, (1754, 300), "Cele terminate în 5 stau între zecile rotunde și se termină toate în 25", 58, GRI)
    numere = list(range(10, 101, 5))
    coloane = [numere[:10], numere[10:]]
    for c, lista in enumerate(coloane):
        x = 900 + c * 1700
        for r, n in enumerate(lista):
            y = 540 + r * 172
            if n % 10 == 5:
                dreptunghi(d, (x - 560, y - 72), (x + 560, y + 72), ROZ, None, 5, 30)
                col = ROZ
            else:
                col = MOV
            text(d, (x - 60, y), f"{n}²", 84, col, bold=True, ancora="rm")
            text(d, (x, y), "=", 84, GRI, bold=True)
            text(d, (x + 60, y), f"{n * n}", 84, col, bold=True, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def patratul_taiat():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "De ce „ori următorul”?", 120, MOV, bold=True)
    text(d, (1754, 300), "Un pătrat de 35 pe 35, tăiat în bucăți", 60, GRI)
    u = 30  # pixeli pentru o unitate
    # stânga: pătratul de 35 pe 35
    x0, y0 = 330, 560
    a, b = 30 * u, 5 * u
    dreptunghi(d, (x0, y0), (x0 + a, y0 + a), MOV, MOV_DESCHIS, 6, 0)
    dreptunghi(d, (x0 + a, y0), (x0 + a + b, y0 + a), TURCOAZ, TURCOAZ_DESCHIS, 6, 0)
    dreptunghi(d, (x0, y0 + a), (x0 + a, y0 + a + b), TURCOAZ, TURCOAZ_DESCHIS, 6, 0)
    dreptunghi(d, (x0 + a, y0 + a), (x0 + a + b, y0 + a + b), ROZ, ROZ_DESCHIS, 6, 0)
    text(d, (x0 + a / 2, y0 + a / 2 - 50), "30 × 30", 72, MOV, bold=True)
    text(d, (x0 + a / 2, y0 + a / 2 + 50), "900", 72, MOV, bold=True)
    text(d, (x0 + a + b / 2, y0 + a / 2), "150", 54, TURCOAZ, bold=True)
    text(d, (x0 + a / 2, y0 + a + b / 2), "150", 54, TURCOAZ, bold=True)
    text(d, (x0 + a + b / 2, y0 + a + b / 2), "25", 50, ROZ, bold=True)
    text(d, (x0 + a / 2, y0 - 50), "30", 54, GRI, bold=True)
    text(d, (x0 + a + b / 2, y0 - 50), "5", 54, GRI, bold=True)
    text(d, (x0 - 55, y0 + a / 2), "30", 54, GRI, bold=True)
    text(d, (x0 - 55, y0 + a + b / 2), "5", 54, GRI, bold=True)
    text(d, (x0 + (a + b) / 2, y0 + a + b + 150), "900 + 150 + 150 + 25", 64, MOV, bold=True)
    # săgeata: mutăm fâșia de jos
    sageata(d, 1540, 1720, y0 + a / 2, ROZ, 14)
    text(d, (1660, y0 + a / 2 - 90), "mut fâșia", 50, ROZ, bold=True)
    text(d, (1660, y0 + a / 2 + 90), "de jos", 50, ROZ, bold=True)
    # dreapta: dreptunghiul de 30 pe 40 și colțul de 5 pe 5
    x1 = 1990
    dreptunghi(d, (x1, y0), (x1 + a, y0 + a), MOV, MOV_DESCHIS, 6, 0)
    dreptunghi(d, (x1 + a, y0), (x1 + a + b, y0 + a), TURCOAZ, TURCOAZ_DESCHIS, 6, 0)
    dreptunghi(d, (x1 + a + b, y0), (x1 + a + 2 * b, y0 + a), TURCOAZ, TURCOAZ_DESCHIS, 6, 0)
    text(d, (x1 + a + b / 2, y0 + a / 2), "150", 54, TURCOAZ, bold=True)
    text(d, (x1 + a + 1.5 * b, y0 + a / 2), "150", 54, TURCOAZ, bold=True)
    text(d, (x1 + a / 2, y0 + a / 2), "900", 72, MOV, bold=True)
    text(d, (x1 + (a + 2 * b) / 2, y0 - 50), "40", 54, GRI, bold=True)
    text(d, (x1 - 55, y0 + a / 2), "30", 54, GRI, bold=True)
    xc, yc = x1 + a + b, y0 + a + 40  # colțul de 5 pe 5 rămâne deoparte
    dreptunghi(d, (xc, yc), (xc + b, yc + b), ROZ, ROZ_DESCHIS, 6, 0)
    text(d, (xc + b / 2, yc + b / 2), "25", 50, ROZ, bold=True)
    text(d, (x1 + (a + 2 * b) / 2, y0 + a + b + 150), "30 × 40 = 1200, plus 25", 64, MOV, bold=True)
    text(d, (1754, 2060), "Cu o fâșie mutată, pătratul devine 30 pe 40, adică 3 × 4 sute.", 66, MOV, bold=True)
    text(d, (1754, 2190), "În colț rămâne mereu 5 × 5 = 25. Deci 35² = 1225.", 62, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Pătratul numerelor terminate în 5", 92, MOV, bold=True)
    text(d, (160, 330), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 450), "1. Se termină în 5 și e înmulțit cu el însuși? Încercuiește DA sau NU.", 46, MOV, ancora="lm")
    text(d, (160, 530), "2. Dacă e DA: în față ori următorul, apoi lipești 25.", 46, MOV, ancora="lm")
    y = 660
    for x, t in ((330, "înmulțirea"), (800, "merge?"), (1330, "în față ori următorul"), (2020, "rezultatul")):
        text(d, (x, y), t, 44, GRI, bold=True)
    exercitii = ["25²", "65²", "36²", "95²", "105²", "35 × 45", "55²", "145²"]
    y = 750
    for ex in exercitii:
        text(d, (330, y + 70), ex, 76, MOV, bold=True)
        text(d, (720, y + 70), "DA", 54, MOV, bold=True)
        text(d, (880, y + 70), "NU", 54, MOV, bold=True)
        dreptunghi(d, (1080, y), (1580, y + 140), MOV, None, 5, 20)
        dreptunghi(d, (1760, y), (2280, y + 140), MOV, None, 5, 20)
        y += 185
    # invers
    y = 2300
    text(d, (160, y), "3. Invers: ce număr terminat în 5 are pătratul acesta?", 46, MOV, ancora="lm")
    text(d, (160, y + 75), "    Tai 25 de la sfârșit și cauți doi vecini care dau ce a rămas.", 46, MOV, ancora="lm")
    for i, p in enumerate(("4225", "2025", "13225")):
        x = 200 + i * 760
        text(d, (x, y + 220), p, 72, MOV, bold=True, ancora="lm")
        latp = latime(p, 72)
        text(d, (x + latp + 40, y + 220), "→", 72, GRI, bold=True, ancora="lm")
        dreptunghi(d, (x + latp + 140, y + 150), (x + latp + 400, y + 290), MOV, None, 5, 20)
    # ajutorul: vecinii de la 10 la 30
    y = 2720
    dreptunghi(d, (160, y - 70), (2320, 3380), GRI, None, 5, 30)
    text(d, (1240, y), "Ajutor: vecinii de la 10 la 30", 46, MOV, bold=True)
    vecini = [(n, n + 1) for n in range(10, 31)]
    for i, (a, b) in enumerate(vecini):
        col, rand = i // 7, i % 7
        text(d, (260 + col * 720, y + 100 + rand * 78), f"{a} × {b} = {a * b}", 50, MOV, ancora="lm")
    subsol(d, 2480, 3508)
    return img


def bilete(valori, px, titlu, col, seed):
    """O pagină A4 cu 10 bilete de bingo, câte 4 valori diferite pe bilet, fiecare bilet altfel."""
    rnd = random.Random(seed)
    toate = list(itertools.combinations(valori, 4))
    rnd.shuffle(toate)
    alese, folosiri = [], {v: 0 for v in valori}
    # alegem pe rând biletul care folosește valorile cel mai puțin folosite până acum
    ramase = toate[:]
    while len(alese) < 10:
        ramase.sort(key=lambda c: (sum(folosiri[v] for v in c), toate.index(c)))
        comb = ramase.pop(0)
        alese.append(sorted(comb))
        for v in comb:
            folosiri[v] += 1
    img, d = pagina(A4_PORT)
    text(d, (1240, 130), titlu, 60, MOV, bold=True)
    lat, inalt = 1060, 600
    for i, comb in enumerate(alese):
        x = 150 + (i % 2) * (lat + 60)
        y = 230 + (i // 2) * (inalt + 40)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 5, 30)
        text(d, (x + lat / 2, y + 70), "BINGO cu pătrate", 44, col, bold=True)
        for j, v in enumerate(comb):
            cx = x + 60 + (j % 2) * 480
            cy = y + 130 + (j // 2) * 225
            dreptunghi(d, (cx, cy), (cx + 460, cy + 205), col, None, 5, 24)
            text(d, (cx + 230, cy + 102), str(v), px, MOV, bold=True)
    text(d, (1240, 3440), "Se decupează pe liniile gri. Un bilet de copil.", 40, GRI)
    return img, folosiri


if __name__ == "__main__":
    n = "2.07 - "
    salveaza([regula()], IESIRE / (n + "1 Regula, 35 si 115 la patrat"))
    salveaza([tabelul()], IESIRE / (n + "2 Tabelul patratelor din 5 in 5"))
    salveaza([patratul_taiat()], IESIRE / (n + "3 Patratul taiat, 35 ori 35"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, patratul terminat in 5"))
    numere = [a * 10 + 5 for a in range(1, 10)]
    rezultate = [k * k for k in numere]
    b1, f1 = bilete(rezultate, 100, "Runda 1: se strigă numărul, acoperi rezultatul", ROZ, 207)
    b2, f2 = bilete(numere, 120, "Runda 2: se strigă rezultatul, acoperi numărul", TURCOAZ, 208)
    print("folosiri runda 1:", f1)
    print("folosiri runda 2:", f2)
    salveaza([b1, b2] + cartonase(numere, 300, MOV) + cartonase(rezultate, 170, ROZ),
             IESIRE / (n + "5 Bingo cu patrate, bilete si cartonase"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
