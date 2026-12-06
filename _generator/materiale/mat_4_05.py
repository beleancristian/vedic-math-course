"""Materialele de printat pentru ghidul 4.05 - Pătratul aproape de 100 (Pătratul numerelor apropiate de o bază).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_4_05.py``.
Scrie în `Ghiduri de predare/Treapta 4/4.05 - Patratul aproape de 100/Materiale/`.
Așezarea în două coloane e aceeași ca la 2.05 (Aproape de 100), ca să se vadă că e aceeași regulă.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ,
                   dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 4"
          / "4.05 - Patratul aproape de 100" / "Materiale")


def lat_text(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def text_colorat(d, xy, bucati, px, bold=True, ancora="m"):
    """Text din bucăți de culori diferite, centrat pe xy (ancora "m") sau pornind de la xy (ancora "l")."""
    total = sum(lat_text(t, px, bold) for t, _ in bucati)
    x = xy[0] - total / 2 if ancora == "m" else xy[0]
    for t, col in bucati:
        text(d, (x, xy[1]), t, px, col, bold=bold, ancora="lm")
        x += lat_text(t, px, bold)


def sageata(d, a, b, col, grosime=14, varf=60):
    linie(d, a, b, col, grosime)
    ung = math.atan2(b[1] - a[1], b[0] - a[0])
    p1 = (b[0] - varf * math.cos(ung - 0.45), b[1] - varf * math.sin(ung - 0.45))
    p2 = (b[0] - varf * math.cos(ung + 0.45), b[1] - varf * math.sin(ung + 0.45))
    d.polygon([(b[0] * S, b[1] * S), (p1[0] * S, p1[1] * S), (p2[0] * S, p2[1] * S)], fill=col)


def schema_lunga(d, x0, y0, a, da, stanga, dreapta):
    """Așezarea de la 2.05: numărul scris de două ori, ce lipsește în dreapta, rezultatul sub linie."""
    nx, dx, sep = x0 + 420, x0 + 1150, x0 + 800
    r1, r2, rez = y0 + 200, y0 + 460, y0 + 790
    text(d, (dx, y0 + 30), "cât lipsește", 56, GRI)
    linie(d, (sep, y0 + 90), (sep, y0 + 920), GRI, 8)
    text(d, (nx, r1), a, 190, MOV, bold=True)
    text(d, (x0 + 70, r2), "×", 150, MOV, bold=True)
    text(d, (nx, r2), a, 190, MOV, bold=True)
    text(d, (dx, r1), da, 170, ROZ, bold=True)
    text(d, (dx, r2), da, 170, ROZ, bold=True)
    linie(d, (x0, y0 + 620), (x0 + 1500, y0 + 620), MOV, 10)
    sageata(d, (nx + 190, r1 + 50), (dx - 150, r2 - 40), TURCOAZ, 14, 70)
    text_colorat(d, (nx, rez), stanga, 190)
    text_colorat(d, (dx, rez), dreapta, 190)


def schema_scurta(d, x0, y0, n, lipsa, stanga, dreapta, antet="cât lipsește", k=1.0, cu_x=False):
    """La pătrat numărul se scrie o singură dată: numărul | ce lipsește, apoi stânga | dreapta.

    k micșorează toată schema (k=0.6 pentru varianta mică). Întoarce (nx, dx, y-ul liniei de rezultat).
    """
    nx, dx, sep = x0 + 420 * k, x0 + 1150 * k, x0 + 800 * k
    r1, rez = y0 + 200 * k, y0 + 530 * k
    text(d, (dx, y0 + 30 * k), antet, 56 * max(k, 0.8), GRI)
    linie(d, (sep, y0 + 90 * k), (sep, y0 + 650 * k), GRI, 8 * k)
    text(d, (nx, r1), n + "²", 190 * k, MOV, bold=True)
    text(d, (dx, r1), lipsa, 170 * k, ROZ, bold=True)
    linie(d, (x0, y0 + 360 * k), (x0 + 1500 * k, y0 + 360 * k), MOV, 10 * k)
    text_colorat(d, (nx, rez), stanga, 190 * k)
    text_colorat(d, (dx, rez), dreapta, 190 * k)
    return nx, dx, rez


def pasi(d, x, y, randuri, pas=290):
    """Pașii din dreapta paginii: (eticheta mică, rândul mare, culoarea rândului mare)."""
    for mic, mare, col in randuri:
        text(d, (x, y), mic, 58, GRI, ancora="lm")
        text(d, (x, y + 105), mare, 96, col, bold=True, ancora="lm")
        y += pas


def rezultat_final(d, x, y, t, eticheta="lipești:", px=220):
    text(d, (x - 40, y), eticheta, 64, GRI, ancora="rm")
    text(d, (x, y), t, px, MOV, bold=True, ancora="lm")


def m1_doua_coloane():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "96² în două coloane", 120, MOV, bold=True)
    text(d, (1754, 300), "Aceeași regulă ca la 97 × 94. Acum ambele numere sunt 96.", 64, GRI)
    schema_lunga(d, 260, 470, "96", "4", [("92", MOV)], [("16", ROZ)])
    text(d, (260, 1560), "Pe scurt, scrii numărul o singură dată:", 58, GRI, ancora="lm")
    nx, dx, rez = schema_scurta(d, 260, 1620, "96", "4", [("92", MOV)], [("16", ROZ)], k=0.62)
    text(d, (260 + 1500 * 0.62 + 90, rez), "→  9216", 130, MOV, bold=True, ancora="lm")
    pasi(d, 2080, 600, [
        ("1. Cât lipsește până la 100?", "96 → 4", ROZ),
        ("2. Stânga: numărul minus ce lipsește", "96 − 4 = 92", TURCOAZ),
        ("3. Dreapta: ce lipsește, la pătrat", "4 × 4 = 16", ROZ),
        ("4. Lipești stânga cu dreapta:", "9216", MOV),
    ])
    text(d, (2080, 1820), "Ambele cruci sunt la fel: 96 − 4.", 58, TURCOAZ, ancora="lm")
    text(d, (2080, 1900), "Ce lipsește e același număr: 4 × 4.", 58, ROZ, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def m2_cate_cifre():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Câte cifre stau în dreapta", 120, MOV, bold=True)
    text(d, (1754, 300), "Câte zerouri are baza, atâtea cifre stau în dreapta", 64, GRI)
    for x0, n, lipsa, st, dr, rez, baza in (
            (200, "98", "2", "96", [("0", PORTOCALIU), ("4", ROZ)], "9604", "Baza 100 are două zerouri, deci 04"),
            (1830, "997", "3", "994", [("00", PORTOCALIU), ("9", ROZ)], "994009", "Baza 1000 are trei zerouri, deci 009")):
        schema_scurta(d, x0, 560, n, lipsa, [(st, MOV)], dr)
        text(d, (x0 + 750, 1420), baza, 64, PORTOCALIU, bold=True)
        rezultat_final(d, x0 + 640, 1700, rez, px=200)
    dreptunghi(d, (500, 2000), (3008, 2240), GRI_DESCHIS, GRI_DESCHIS, 4, 40)
    text(d, (1754, 2120), "Baza 10: o cifră  ·  baza 100: două cifre  ·  baza 1000: trei cifre", 66, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def m3_peste_100():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "104²: peste 100", 120, MOV, bold=True)
    text(d, (1754, 300), "Numărul e peste 100, deci la stânga adunăm", 64, GRI)
    schema_scurta(d, 260, 640, "104", "+4", [("108", MOV)], [("16", ROZ)], antet="cât e peste 100")
    rezultat_final(d, 900, 1700, "10816")
    pasi(d, 2080, 680, [
        ("1. Cu cât e peste 100?", "104 → 4", ROZ),
        ("2. Stânga: numărul plus cât e peste", "104 + 4 = 108", TURCOAZ),
        ("3. Dreapta: la pătrat", "4 × 4 = 16", ROZ),
        ("4. Lipești:", "10816", MOV),
    ])
    text(d, (2080, 1880), "Peste 100 × 100, deci peste 10000.", 58, TURCOAZ, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def m4_transportul():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "88²: când dreapta nu mai încape", 120, MOV, bold=True)
    text(d, (1754, 300), "În dreapta au loc două cifre. A treia trece la stânga.", 64, GRI)
    x0, y0 = 260, 520
    nx, dx, rez = schema_scurta(d, x0, y0, "88", "12", [("76", MOV)], [("1", PORTOCALIU), ("44", ROZ)])
    y2 = y0 + 900
    text_colorat(d, (nx, y2), [("77", MOV)], 190)
    text_colorat(d, (dx, y2), [("44", ROZ)], 190)
    linie(d, (x0 + 800, y0 + 760), (x0 + 800, y2 + 120), GRI, 8)
    x_unu = dx - lat_text("144", 190) / 2 + lat_text("1", 190) / 2
    sageata(d, (x_unu - 20, rez + 100), (nx + 150, y2 - 80), PORTOCALIU, 12, 60)
    rezultat_final(d, 900, 1900, "7744")
    pasi(d, 2080, 560, [
        ("1. Cât lipsește până la 100?", "88 → 12", ROZ),
        ("2. Stânga:", "88 − 12 = 76", TURCOAZ),
        ("3. Dreapta:", "12 × 12 = 144", ROZ),
        ("4. 1 trece la stânga:", "76 + 1 = 77", PORTOCALIU),
        ("5. Lipești:", "7744", MOV),
    ])
    subsol(d, 3508, 2480)
    return img


def m5_baza_10():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Pătratele de la 11 la 19, pe baza 10", 120, MOV, bold=True)
    text(d, (1754, 300), "Baza 10 are un zero, deci în dreapta stă o singură cifră", 64, GRI)
    cols = (330, 860, 1390, 1990)
    for x, t in zip(cols, ("numărul", "stânga", "dreapta", "pătratul")):
        text(d, (x, 450), t, 58, GRI)
    linie(d, (150, 510), (2250, 510), GRI, 6)
    y = 610
    for n in range(11, 20):
        dd = n - 10
        st, dr = n + dd, dd * dd
        if n % 2:
            dreptunghi(d, (150, y - 90), (2250, y + 90), GRI_DESCHIS, GRI_DESCHIS, 2, 20)
        text(d, (cols[0], y), f"{n}²", 96, MOV, bold=True)
        text(d, (cols[1], y), f"{n} + {dd} = {st}", 80, TURCOAZ, bold=True)
        if dr >= 10:
            text_colorat(d, (cols[2], y), [(str(dr // 10), PORTOCALIU), (str(dr % 10), ROZ)], 96)
        else:
            text(d, (cols[2], y), str(dr), 96, ROZ, bold=True)
        text(d, (cols[3], y), str(n * n), 96, MOV, bold=True)
        y += 190
    x = 2450
    text(d, (x, 620), "Exemplul, 16²:", 64, GRI, ancora="lm")
    rand = [("16 + 6 = 22", TURCOAZ), ("6 × 6 = 36", ROZ), ("3 trece la stânga:", PORTOCALIU),
            ("22 + 3 = 25", PORTOCALIU), ("lipești: 256", MOV)]
    y = 760
    for t, col in rand:
        text(d, (x, y), t, 84, col, bold=True, ancora="lm")
        y += 150
    text(d, (x, 1640), "Cifra portocalie", 58, GRI, ancora="lm")
    text(d, (x, 1720), "trece la stânga.", 58, GRI, ancora="lm")
    subsol(d, 3508, 2480)
    return img


FISA_SUB = ["96", "97", "93", "99", "94", "98"]
FISA_PESTE = ["107", "103", "109"]


def celula(d, x0, y0, n, peste=False, model=False):
    """O căsuță din fișă: numărul | cât lipsește, sub linie stânga | dreapta, apoi rezultatul."""
    lat, inalt = 700, 720
    dreptunghi(d, (x0, y0), (x0 + lat, y0 + inalt), MOV if model else GRI, None, 8 if model else 5, 30)
    nx, dx, sep = x0 + 230, x0 + 530, x0 + 390
    r1, r2 = y0 + 140, y0 + 370
    linie(d, (sep, y0 + 50), (sep, y0 + 460), GRI, 5)
    text(d, (nx, r1), n + "²", 110, MOV, bold=True)
    dreptunghi(d, (dx - 90, r1 - 65), (dx + 90, r1 + 65), GRI, None, 4, 18)
    linie(d, (x0 + 40, y0 + 250), (x0 + lat - 40, y0 + 250), MOV, 6)
    dreptunghi(d, (nx - 140, r2 - 60), (nx + 140, r2 + 60), GRI, None, 4, 18)
    dreptunghi(d, (dx - 120, r2 - 60), (dx + 120, r2 + 60), GRI, None, 4, 18)
    text(d, (x0 + 60, y0 + 590), "=", 90, MOV, bold=True)
    dreptunghi(d, (x0 + 130, y0 + 520), (x0 + lat - 50, y0 + 660), GRI, None, 4, 18)
    if model:
        text(d, (dx, r1), "4", 90, MOV, bold=True)
        text(d, (nx, r2), "92", 90, MOV, bold=True)
        text(d, (dx, r2), "16", 90, MOV, bold=True)
        text(d, (x0 + 385, y0 + 590), "9216", 100, MOV, bold=True)
        text(d, (x0 + 10, y0 - 40), "Model:", 44, MOV, bold=True, ancora="lm")


def m6_fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Pătratul aproape de 100", 110, MOV, bold=True)
    text(d, (140, 330), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (140, 450), "1. În căsuța de lângă număr scrie cât îi lipsește până la 100.", 46, MOV, ancora="lm")
    text(d, (140, 520), "2. Sub linie, în stânga: numărul minus ce lipsește. În dreapta: ce lipsește, la pătrat.", 46, MOV, ancora="lm")
    text(d, (140, 590), "3. Lipești. În dreapta stau mereu două cifre: 4 se scrie 04.", 46, MOV, ancora="lm")
    for i, n in enumerate(FISA_SUB):
        celula(d, 140 + (i % 3) * 760, 720 + (i // 3) * 800, n, model=(i == 0))
    text(d, (140, 2360), "Peste 100: scrii cât e peste 100, iar în stânga aduni.", 50, MOV, bold=True, ancora="lm")
    for i, n in enumerate(FISA_PESTE):
        celula(d, 140 + i * 760, 2450, n, peste=True)
    subsol(d, 2480, 3508)
    return img


def m7_oglinda():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Oglinda lui 100", 120, MOV, bold=True)
    text(d, (1754, 300), "Doi vecini la fel de departe de 100 au aceeași dreaptă", 64, GRI)
    text(d, (900, 450), "sub 100", 58, GRI)
    text(d, (1754, 450), "cât de departe", 58, GRI)
    text(d, (2600, 450), "peste 100", 58, GRI)
    y = 590
    for k in range(9, 0, -1):
        a, b = 100 - k, 100 + k
        if k % 2:
            dreptunghi(d, (300, y - 85), (3208, y + 85), GRI_DESCHIS, GRI_DESCHIS, 2, 20)
        pa, pb = str(a * a), str(b * b)
        text_colorat(d, (900, y), [(f"{a}² = ", MOV), (pa[:-2], MOV), (pa[-2:], ROZ)], 96)
        text(d, (1754, y), str(k), 96, TURCOAZ, bold=True)
        text_colorat(d, (2600, y), [(f"{b}² = ", MOV), (pb[:-2], MOV), (pb[-2:], ROZ)], 96)
        y += 190
    subsol(d, 3508, 2480)
    return img


def verifica():
    """Fiecare pătrat din materiale, calculat cu metoda și comparat cu înmulțirea."""
    def metoda(n, baza):
        dd = n - baza
        return (n + dd) * baza + dd * dd
    for n in [96, 98, 104, 88] + list(range(91, 100)) + list(range(101, 110)):
        assert metoda(n, 100) == n * n, n
    assert metoda(997, 1000) == 994009
    for n in range(11, 20):
        assert metoda(n, 10) == n * n, n
    for n in FISA_SUB + FISA_PESTE:
        print(f"{n}² = {int(n) ** 2}")


if __name__ == "__main__":
    verifica()
    n = "4.05 - "
    salveaza([m1_doua_coloane()], IESIRE / (n + "1 96 la patrat in doua coloane"))
    salveaza([m2_cate_cifre()], IESIRE / (n + "2 Cate cifre stau in dreapta"))
    salveaza([m3_peste_100()], IESIRE / (n + "3 104 la patrat, peste 100"))
    salveaza([m4_transportul()], IESIRE / (n + "4 88 la patrat, transportul"))
    salveaza([m5_baza_10()], IESIRE / (n + "5 Patratele de la 11 la 19, pe baza 10"))
    salveaza([m6_fisa_copilului()], IESIRE / (n + "6 Fisa copilului, patratul aproape de 100"))
    salveaza([m7_oglinda()], IESIRE / (n + "7 Oglinda lui 100"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
