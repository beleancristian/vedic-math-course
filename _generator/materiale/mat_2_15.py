"""Materialele de printat pentru ghidul 2.15 - Proporțional și numere deghizate.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_15.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.15 - Proportional si numere deghizate/Materiale/`.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ,
                   dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 2" / "2.15 - Proportional si numere deghizate" / "Materiale"


def lat_text(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def sageata(d, a, b, col, grosime=14, varf=60):
    linie(d, a, b, col, grosime)
    ung = math.atan2(b[1] - a[1], b[0] - a[0])
    p1 = (b[0] - varf * math.cos(ung - 0.45), b[1] - varf * math.sin(ung - 0.45))
    p2 = (b[0] - varf * math.cos(ung + 0.45), b[1] - varf * math.sin(ung + 0.45))
    d.polygon([(b[0] * S, b[1] * S), (p1[0] * S, p1[1] * S), (p2[0] * S, p2[1] * S)], fill=col)


def linie_punctata(d, a, b, col, grosime=10, pas=50):
    lung = math.dist(a, b)
    n = int(lung // pas)
    for i in range(0, n, 2):
        t0, t1 = i / n, min(1, (i + 1) / n)
        linie(d, (a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0),
              (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1), col, grosime)


def ciocolata(d, x0, y0, randuri, coloane, culoare, latura=150):
    """Grilă de pătrățele; culoare(r, c) dă culoarea fiecărui pătrățel."""
    for r in range(randuri):
        for c in range(coloane):
            x, y = x0 + c * latura, y0 + r * latura
            dreptunghi(d, (x + 6, y + 6), (x + latura - 6, y + latura - 6), culoare(r, c), culoare(r, c), 2, 18)


def ciocolata_rupta():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Ciocolata: 5 × 6 = 10 × 3", 120, MOV, bold=True)
    text(d, (1754, 300), "Rupi ciocolata în două și pui o bucată sub cealaltă. Pătrățelele rămân 30.", 60, GRI)
    # stânga: 5 rânduri de câte 6; jumătatea din dreapta e turcoaz
    ciocolata(d, 250, 880, 5, 6, lambda r, c: MOV if c < 3 else TURCOAZ)
    linie_punctata(d, (700, 830), (700, 1680), PORTOCALIU, 12)
    text(d, (700, 1760), "5 rânduri, câte 6", 60, GRI)
    text(d, (700, 1890), "5 × 6 = 30", 110, MOV, bold=True)
    # săgeata
    sageata(d, (1300, 1255), (1850, 1255), PORTOCALIU, 16, 70)
    text(d, (1575, 1150), "rupi în două", 58, PORTOCALIU, bold=True)
    text(d, (1575, 1360), "pui sub", 58, PORTOCALIU, bold=True)
    # dreapta: 10 rânduri de câte 3
    ciocolata(d, 2020, 500, 10, 3, lambda r, c: MOV if r < 5 else TURCOAZ)
    linie_punctata(d, (1970, 1250), (2520, 1250), PORTOCALIU, 12)
    x = 2640
    text(d, (x, 1000), "10 rânduri, câte 3", 60, GRI, ancora="lm")
    text(d, (x, 1140), "10 × 3 = 30", 110, MOV, bold=True, ancora="lm")
    text(d, (x, 1400), "rândurile: 5 → 10", 60, ROZ, bold=True, ancora="lm")
    text(d, (x, 1500), "dublu", 60, ROZ, ancora="lm")
    text(d, (x, 1680), "pe rând: 6 → 3", 60, TURCOAZ, bold=True, ancora="lm")
    text(d, (x, 1780), "jumătate", 60, TURCOAZ, ancora="lm")
    text(d, (1754, 2230), "Dublu aici, jumătate acolo: ciocolata e aceeași.", 76, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def pasi(d, x, y, randuri, pas=290):
    for mic, mare, col in randuri:
        text(d, (x, y), mic, 58, GRI, ancora="lm")
        text(d, (x, y + 105), mare, 96, col, bold=True, ancora="lm")
        y += pas


def exemplul_35_18():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "35 × 18 = 70 × 9", 120, MOV, bold=True)
    text(d, (1754, 300), "Dublu aici, jumătate acolo: rezultatul rămâne același", 64, GRI)
    xa, xb, xs = 520, 1180, 850
    text(d, (xa, 700), "35", 220, MOV, bold=True)
    text(d, (xs, 700), "×", 170, MOV, bold=True)
    text(d, (xb, 700), "18", 220, MOV, bold=True)
    sageata(d, (xa, 850), (xa, 1140), ROZ, 16, 70)
    sageata(d, (xb, 850), (xb, 1140), TURCOAZ, 16, 70)
    text(d, (xa - 60, 1000), "dublu", 64, ROZ, bold=True, ancora="rm")
    text(d, (xb + 60, 1000), "jumătate", 64, TURCOAZ, bold=True, ancora="lm")
    text(d, (xa, 1300), "70", 220, ROZ, bold=True)
    text(d, (xs, 1300), "×", 170, MOV, bold=True)
    text(d, (xb, 1300), "9", 220, TURCOAZ, bold=True)
    linie(d, (300, 1500), (1400, 1500), MOV, 10)
    text(d, (xs, 1720), "630", 260, MOV, bold=True)
    pasi(d, 1900, 620, [
        ("1. Care devine rotund dacă îl dublezi?", "35 → 70", ROZ),
        ("2. Celălalt se înjumătățește fără rest?", "18 → 9", TURCOAZ),
        ("3. Un singur produs din tablă:", "7 × 9 = 63", MOV),
        ("4. Pui zeroul la sfârșit:", "630", MOV),
    ])
    text(d, (1900, 1880), "Pe abac: patru produse din tablă.", 60, GRI, ancora="lm")
    text(d, (1900, 1970), "Cu perechea ușoară: unul singur.", 60, GRI, ancora="lm")
    text(d, (1754, 2250), "Niciodată dublu la amândouă.", 76, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def perechile_prietene():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Perechile prietene", 120, MOV, bold=True)
    text(d, (1754, 300), "Le știi pe de rost. Apoi le cauți ascunse în exerciții.", 64, GRI)
    cutii = [
        ("2 × 5 = 10", "5 → 10", ROZ),
        ("4 × 25 = 100", "25 → 50 → 100", TURCOAZ),
        ("8 × 125 = 1000", "125 → 250 → 500 → 1000", PORTOCALIU),
    ]
    for i, (mare, mic, col) in enumerate(cutii):
        x0 = 154 + i * 1100
        dreptunghi(d, (x0, 430), (x0 + 1000, 900), col, None, 10, 40)
        text(d, (x0 + 500, 610), mare, 120, col, bold=True)
        text(d, (x0 + 500, 790), mic, 56, GRI)
    exemple = [
        ("25 × 36", "Lui 25 îi trebuie un 4.", "36 = 4 × 9", "100 × 9 = 900", "36 la 4: jumătate de două ori, 18, apoi 9", TURCOAZ),
        ("125 × 24", "Lui 125 îi trebuie un 8.", "24 = 8 × 3", "1000 × 3 = 3000", "24 la 8: jumătate de trei ori, 12, 6, apoi 3", PORTOCALIU),
    ]
    for i, (ex, caut, desc, rez, ajutor, col) in enumerate(exemple):
        x0 = 154 + i * 1650
        cx = x0 + 775
        dreptunghi(d, (x0, 1030), (x0 + 1550, 2180), GRI, None, 6, 40)
        text(d, (cx, 1180), ex, 150, MOV, bold=True)
        text(d, (cx, 1360), caut, 60, GRI)
        text(d, (cx, 1520), desc, 110, col, bold=True)
        text(d, (cx, 1760), rez, 140, MOV, bold=True)
        text(d, (cx, 1990), ajutor, 54, GRI)
    subsol(d, 3508, 2480)
    return img


ASCUNSE = [("75", "3 × 25", "× 4", "300"), ("175", "7 × 25", "× 4", "700"), ("225", "9 × 25", "× 4", "900"),
           ("375", "3 × 125", "× 8", "3000"), ("625", "5 × 125", "× 8", "5000"), ("875", "7 × 125", "× 8", "7000")]


def perechile_ascunse():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Perechile ascunse", 120, MOV, bold=True)
    text(d, (1754, 300), "Sub 75 stă 3 × 25. Deci 75 × 4 face 3 × 100, adică 300.", 64, GRI)
    col_x = [330, 850, 1400, 1900]
    antet = ["numărul", "ascunde", "perechea", "face"]
    for x, t in zip(col_x, antet):
        text(d, (x, 520), t, 56, GRI)
    linie(d, (130, 590), (2150, 590), GRI_DESCHIS, 6)
    y = 720
    for i, (n, asc, per, rez) in enumerate(ASCUNSE):
        col = TURCOAZ if i < 3 else PORTOCALIU
        text(d, (col_x[0], y), n, 100, MOV, bold=True)
        text(d, (col_x[1], y), asc, 90, col, bold=True)
        text(d, (col_x[2], y), per, 90, col, bold=True)
        text(d, (col_x[3], y), rez, 100, MOV, bold=True)
        y += 240
    linie(d, (2300, 500), (2300, 2200), GRI_DESCHIS, 6)
    exemple = [("75 × 28", "28 = 4 × 7", "300 × 7 = 2100", TURCOAZ),
               ("375 × 24", "24 = 8 × 3", "3000 × 3 = 9000", PORTOCALIU)]
    y = 620
    for ex, desc, rez, col in exemple:
        text(d, (2880, y), ex, 120, MOV, bold=True)
        text(d, (2880, y + 190), desc, 90, col, bold=True)
        text(d, (2880, y + 360), rez, 90, MOV, bold=True)
        y += 820
    subsol(d, 3508, 2480)
    return img


FISA = [("35", "18", "70", "9", "630"), ("45", "16", "90", "8", "720"), ("15", "26", "30", "13", "390"),
        ("25", "28", "100", "7", "700"), ("5", "64", "10", "32", "320"), ("125", "16", "1000", "2", "2000"),
        ("35", "17", None, None, "595"), ("25", "32", "100", "8", "800"), ("15", "34", "30", "17", "510")]


def celula(d, x0, y0, a, b, model=None):
    lat, inalt = 700, 830
    dreptunghi(d, (x0, y0), (x0 + lat, y0 + inalt), MOV if model else GRI, None, 8 if model else 5, 30)
    text(d, (x0 + lat / 2, y0 + 150), f"{a} × {b}", 120, MOV, bold=True)
    # = [ ] × [ ]
    y1 = y0 + 400
    text(d, (x0 + 65, y1), "=", 90, MOV, bold=True)
    dreptunghi(d, (x0 + 120, y1 - 75), (x0 + 330, y1 + 75), GRI, None, 4, 18)
    text(d, (x0 + 400, y1), "×", 90, MOV, bold=True)
    dreptunghi(d, (x0 + 470, y1 - 75), (x0 + 670, y1 + 75), GRI, None, 4, 18)
    # = [      ]
    y2 = y0 + 660
    text(d, (x0 + 65, y2), "=", 90, MOV, bold=True)
    dreptunghi(d, (x0 + 120, y2 - 85), (x0 + 670, y2 + 85), GRI, None, 4, 18)
    if model:
        pa, pb, rez = model
        text(d, (x0 + 225, y1), pa, 90, MOV, bold=True)
        text(d, (x0 + 570, y1), pb, 90, MOV, bold=True)
        text(d, (x0 + 395, y2), rez, 110, MOV, bold=True)
        text(d, (x0 + 10, y0 - 40), "Model:", 44, MOV, bold=True, ancora="lm")


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Caută perechea ușoară", 110, MOV, bold=True)
    text(d, (140, 330), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (140, 450), "1. Dublu la un număr, jumătate la celălalt, până iese un produs ușor.", 46, MOV, ancora="lm")
    text(d, (140, 520), "2. Scrie perechea ușoară în căsuțele din mijloc, apoi rezultatul jos.", 46, MOV, ancora="lm")
    text(d, (140, 590), "3. Dacă nu merge, scrie NU în căsuțe și fă exercițiul pe abac.", 46, MOV, ancora="lm")
    for i, (a, b, pa, pb, rez) in enumerate(FISA):
        x0 = 140 + (i % 3) * 760
        y0 = 720 + (i // 3) * 880
        celula(d, x0, y0, a, b, model=(pa, pb, rez) if i == 0 else None)
    subsol(d, 2480, 3508)
    return img


def cartonase_mixte(numere, col):
    """Ca `cartonase` din desen.py, dar cu mărimea cifrelor potrivită fiecărui număr (125 și 0,25 sunt late)."""
    pagini = []
    lat, inalt, marg, spatiu = 530, 610, 120, 40
    for start in range(0, len(numere), 20):
        img, d = pagina(A4_PORT)
        for i, n in enumerate(numere[start:start + 20]):
            t = str(n)
            px = 260
            while lat_text(t, px) > 400:
                px -= 10
            x = marg + (i % 4) * (lat + spatiu)
            y = 180 + (i // 4) * (inalt + spatiu)
            dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
            text(d, (x + lat / 2, y + inalt / 2 - 20), t, px, col, bold=True)
            # linia de sub număr arată unde e josul (9 să nu fie citit 6)
            jos = px * 0.5 + (55 if "," in t else 0)  # virgula coboară sub rând: linia stă mai jos, ca să n-o atingă
            linie(d, (x + lat * 0.3, y + inalt / 2 + jos), (x + lat * 0.7, y + inalt / 2 + jos), col, 14)
            text(d, (x + 50, y + 60), t, 40, GRI, ancora="lm")
        text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
        pagini.append(img)
    return pagini


if __name__ == "__main__":
    # verificări: fiecare pereche ușoară are același produs cu exercițiul
    for a, b, pa, pb, rez in FISA:
        assert int(a) * int(b) == int(rez), (a, b)
        if pa:
            assert int(pa) * int(pb) == int(rez), (a, b, pa, pb)
        print(f"{a} × {b} = {pa} × {pb} = {rez}" if pa else f"{a} × {b} = {rez} (nu merge)")
    for n, asc, per, rez in ASCUNSE:
        x, y = asc.split(" × ")
        assert int(x) * int(y) == int(n) and int(n) * int(per[2:]) == int(rez), n
    assert 75 * 28 == 300 * 7 == 2100 and 375 * 24 == 3000 * 3 == 9000
    assert 25 * 36 == 100 * 9 == 900 and 125 * 24 == 1000 * 3 == 3000
    n = "2.15 - "
    salveaza([ciocolata_rupta()], IESIRE / (n + "1 Ciocolata, 5 ori 6 si 10 ori 3"))
    salveaza([exemplul_35_18()], IESIRE / (n + "2 35 ori 18 si 70 ori 9"))
    salveaza([perechile_prietene()], IESIRE / (n + "3 Perechile prietene"))
    salveaza([perechile_ascunse()], IESIRE / (n + "4 Perechile ascunse"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, perechea usoara"))
    pag1 = [2, 2, 2, 5, 5, 5, 4, 4, 4, 25, 25, 25, 8, 8, 8, 125, 125, 125, 7, 13]
    pag2 = [3, 3, 3, 37, 37, 37, 9, 7, "0,5", "0,5", "0,5", 2, 2, 2, "0,25", "0,25", "0,25", 4, 4, 4]
    salveaza(cartonase_mixte(pag1, MOV) + cartonase_mixte(pag2, ROZ), IESIRE / (n + "6 Cartonase pentru jocul Perechile prietene"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
