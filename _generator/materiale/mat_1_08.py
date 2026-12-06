"""Materialele de printat pentru ghidul 1.08 - Pe bucăți (Separarea numerelor).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_1_08.py``.
Scrie în `Ghiduri de predare/Treapta 1/1.08 - Pe bucati/Materiale/`.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ,
                   abac, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 1" / "1.08 - Pe bucati" / "Materiale"

STANGA, DREAPTA, TRECE = MOV, ROZ, PORTOCALIU


def lat_text(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def text_colorat(d, xy, bucati, px, bold=True):
    """Text centrat pe xy, din bucăți de culori diferite: [("0", PORTOCALIU), ("9", ROZ)]."""
    total = sum(lat_text(t, px, bold) for t, _ in bucati)
    x = xy[0] - total / 2
    for t, col in bucati:
        text(d, (x, xy[1]), t, px, col, bold=bold, ancora="lm")
        x += lat_text(t, px, bold)


def sageata(d, a, b, col, grosime=14, varf=60):
    linie(d, a, b, col, grosime)
    ung = math.atan2(b[1] - a[1], b[0] - a[0])
    p1 = (b[0] - varf * math.cos(ung - 0.45), b[1] - varf * math.sin(ung - 0.45))
    p2 = (b[0] - varf * math.cos(ung + 0.45), b[1] - varf * math.sin(ung + 0.45))
    d.polygon([(b[0] * S, b[1] * S), (p1[0] * S, p1[1] * S), (p2[0] * S, p2[1] * S)], fill=col)


def taietura(d, x, y1, y2, col=TURCOAZ, grosime=12, pas=60):
    """Linia de tăietură, punctată, ca să se vadă că e o tăietură și nu cifra 1."""
    y = y1
    while y < y2:
        linie(d, (x, y), (x, min(y + pas * 0.6, y2)), col, grosime)
        y += pas


def schema(d, x0, y0, randuri, rezultat, px=180, lat=1500):
    """Numerele tăiate în două coloane, cu linia punctată între ele, și rezultatul sub linie.

    randuri: [(semn, stanga, dreapta)], de exemplu [("", "34", "56"), ("+", "21", "34")].
    rezultat: (bucăți colorate stânga, bucăți colorate dreapta).
    Întoarce (x stânga, x dreapta, y rezultat), pentru desenele care se adaugă dedesubt.
    """
    sx, dx, cut = x0 + lat * 0.36, x0 + lat * 0.74, x0 + lat * 0.55
    y = y0 + 150
    for semn, st, dr in randuri:
        if semn:
            text(d, (x0 + 20, y), semn, px * 0.8, MOV, bold=True, ancora="lm")
        text(d, (sx, y), st, px, STANGA, bold=True)
        text(d, (dx, y), dr, px, DREAPTA, bold=True)
        y += px * 1.45
    y_linie = y - px * 0.55
    linie(d, (x0, y_linie), (x0 + lat, y_linie), MOV, 10)
    y_rez = y_linie + px * 0.95
    text_colorat(d, (sx, y_rez), rezultat[0], px)
    text_colorat(d, (dx, y_rez), rezultat[1], px)
    taietura(d, cut, y0 + 30, y_rez + px * 0.6)
    return sx, dx, y_rez


def pasi(d, x, y, randuri, pas=290):
    """Pașii din dreapta paginii: (eticheta mică, rândul mare, culoarea rândului mare)."""
    for mic, mare, col in randuri:
        text(d, (x, y), mic, 58, GRI, ancora="lm")
        text(d, (x, y + 105), mare, 96, col, bold=True, ancora="lm")
        y += pas


def rezultat_final(d, x, y, t, eticheta="lipești:", px=220):
    text(d, (x - 40, y), eticheta, 64, GRI, ancora="rm")
    text(d, (x, y), t, px, MOV, bold=True, ancora="lm")


def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "3456 pe abac, tăiat în două", 120, MOV, bold=True)
    text(d, (1754, 300), "Fiecare bucată are două tije", 64, GRI)
    x0, y0 = 1054, 560
    abac(d, x0, y0, (3, 4, 5, 6), "34 | 56")
    cut = x0 + 700
    taietura(d, cut, y0 - 160, y0 + 1320, TURCOAZ, 16, 70)
    text(d, (x0 + 380, y0 - 90), "34 de sute", 80, STANGA, bold=True)
    text(d, (x0 + 1020, y0 - 90), "56", 80, DREAPTA, bold=True)
    text(d, (560, 1100), "stânga:", 64, GRI)
    text(d, (560, 1220), "3400", 120, STANGA, bold=True)
    text(d, (2950, 1100), "dreapta:", 64, GRI)
    text(d, (2950, 1220), "56", 120, DREAPTA, bold=True)
    text(d, (1754, 2230), "3456 = 3400 + 56", 80, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def adunarea():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "3456 + 2134 pe bucăți", 120, MOV, bold=True)
    text(d, (1754, 300), "Tai, calculez fiecare bucată, lipesc", 64, GRI)
    schema(d, 260, 520, [("", "34", "56"), ("+", "21", "34")], ([("55", STANGA)], [("90", DREAPTA)]))
    rezultat_final(d, 900, 1760, "5590")
    pasi(d, 2080, 620, [
        ("1. Tai, două cifre de la dreapta:", "34 | 56    21 | 34", TURCOAZ),
        ("2. Stânga:", "34 + 21 = 55", STANGA),
        ("3. Dreapta:", "56 + 34 = 90", DREAPTA),
        ("4. Lipești:", "5590", MOV),
    ])
    text(d, (2080, 1840), "55 de sute și încă 90", 58, GRI, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def transportul():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "3456 + 2164: când dreapta trece de 99", 120, MOV, bold=True)
    text(d, (1754, 300), "În dreapta au loc doar două cifre. Suta trece la stânga.", 64, GRI)
    x0, y0 = 260, 440
    sx, dx, y_rez = schema(d, x0, y0, [("", "34", "56"), ("+", "21", "64")],
                           ([("55", STANGA)], [("1", TRECE), ("20", DREAPTA)]))
    y2 = y_rez + 330
    text_colorat(d, (sx, y2), [("56", STANGA)], 180)
    text_colorat(d, (dx, y2), [("20", DREAPTA)], 180)
    taietura(d, x0 + 1500 * 0.55, y2 - 110, y2 + 110)
    x_unu = dx - lat_text("120", 180) / 2 + lat_text("1", 180) / 2
    sageata(d, (x_unu - 10, y_rez + 90), (sx + 120, y2 - 90), TRECE, 12, 60)
    rezultat_final(d, 900, y2 + 330, "5620")
    pasi(d, 2080, 560, [
        ("1. Întâi te uiți la dreapta:", "56 + 64 = 120", DREAPTA),
        ("2. Trece de 99, deci 1 trece la stânga:", "34 + 21 + 1 = 56", STANGA),
        ("3. În dreapta rămâne:", "20", DREAPTA),
        ("4. Lipești:", "5620", MOV),
    ])
    text(d, (2080, 1840), "Nu 55120: 3456 + 2164 e sub 6000,", 58, TRECE, ancora="lm")
    text(d, (2080, 1920), "deci are patru cifre.", 58, TRECE, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def doua_locuri():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "În dreapta stau mereu două cifre", 120, MOV, bold=True)
    text(d, (1754, 300), "Dacă bucata din dreapta iese de o cifră, pui un zero în față", 64, GRI)
    # stânga paginii: scăderea
    schema(d, 180, 480, [("", "56", "98"), ("−", "23", "95")],
           ([("33", STANGA)], [("0", TRECE), ("3", DREAPTA)]), px=170, lat=1450)
    rezultat_final(d, 700, 1580, "3303", eticheta="", px=200)
    text(d, (905, 1800), "98 − 95 = 3, scris 03", 64, DREAPTA, bold=True)
    text(d, (905, 1900), "Nu 333: 5698 − 2395 e peste 3000.", 56, TRECE)
    # dreapta paginii: înmulțirea
    schema(d, 1880, 480, [("", "42", "03"), ("× 3", "", "")],
           ([("126", STANGA)], [("0", TRECE), ("9", DREAPTA)]), px=170, lat=1450)
    rezultat_final(d, 2400, 1580, "12609", eticheta="", px=200)
    text(d, (2605, 1800), "3 × 3 = 9, scris 09", 64, DREAPTA, bold=True)
    text(d, (2605, 1900), "Nu 1269: 3 × 4000 face 12000.", 56, TRECE)
    linie(d, (1754, 480), (1754, 2000), GRI_DESCHIS, 6)
    subsol(d, 3508, 2480)
    return img


FISA = [("4718 + 2356", "70", "74", "7074"),
        ("2614 + 5163", "", "", ""),
        ("3547 + 2138", "", "", ""),
        ("7865 − 3452", "", "", ""),
        ("2 × 4327", "", "", ""),
        ("3 × 2131", "", "", ""),
        ("4586 + 2735", "", "", ""),
        ("6897 − 2493", "", "", ""),
        ("2 × 3452", "", "", "")]


def celula(d, x0, y0, enunt, st, dr, rez, model=False):
    """O căsuță din fișă: exercițiul, stânga | dreapta, rezultatul."""
    lat, inalt = 700, 820
    dreptunghi(d, (x0, y0), (x0 + lat, y0 + inalt), MOV if model else GRI, None, 8 if model else 5, 30)
    cx = x0 + lat / 2
    if model:
        # în model, numerele sunt tăiate: bucățile stau puțin depărtate, cu linia între ele
        bucati, gol = ["47", "18 + 23", "56"], 36
        total = sum(lat_text(b, 84) for b in bucati) + 2 * gol
        x = cx - total / 2
        for i, b in enumerate(bucati):
            text(d, (x, y0 + 130), b, 84, MOV, bold=True, ancora="lm")
            x += lat_text(b, 84)
            if i < 2:
                linie(d, (x + gol / 2, y0 + 80), (x + gol / 2, y0 + 180), MOV, 8)
                x += gol
    else:
        text(d, (cx, y0 + 130), enunt, 84, MOV, bold=True)
    text(d, (x0 + 185, y0 + 270), "stânga", 40, GRI)
    text(d, (x0 + 515, y0 + 270), "dreapta", 40, GRI)
    dreptunghi(d, (x0 + 60, y0 + 310), (x0 + 310, y0 + 460), GRI, None, 4, 18)
    dreptunghi(d, (x0 + 390, y0 + 310), (x0 + 640, y0 + 460), GRI, None, 4, 18)
    linie(d, (cx, y0 + 290), (cx, y0 + 480), MOV, 10)
    text(d, (x0 + 80, y0 + 640), "=", 90, MOV, bold=True)
    dreptunghi(d, (x0 + 150, y0 + 560), (x0 + lat - 60, y0 + 720), GRI, None, 4, 18)
    if model:
        text(d, (x0 + 185, y0 + 385), st, 90, MOV, bold=True)
        text(d, (x0 + 515, y0 + 385), dr, 90, MOV, bold=True)
        text(d, (x0 + 395, y0 + 640), rez, 100, MOV, bold=True)
        text(d, (x0 + 10, y0 - 40), "Model:", 44, MOV, bold=True, ancora="lm")


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Pe bucăți", 110, MOV, bold=True)
    text(d, (140, 330), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (140, 450), "1. Taie cu o linie numerele lungi, două cifre de la dreapta.", 46, MOV, ancora="lm")
    text(d, (140, 520), "2. Calculează stânga și dreapta. În dreapta stau mereu două cifre: 4 se scrie 04.", 46, MOV, ancora="lm")
    text(d, (140, 590), "3. Dacă dreapta trece de 99, 1 trece la stânga. Apoi lipești.", 46, MOV, ancora="lm")
    for i, (enunt, st, dr, rez) in enumerate(FISA):
        x0 = 140 + (i % 3) * 760
        y0 = 720 + (i // 3) * 880
        celula(d, x0, y0, enunt, st, dr, rez, model=(i == 0))
    subsol(d, 2480, 3508)
    return img


def verifica_fisa():
    """Calculează răspunsurile fișei pe bucăți și le compară cu calculul direct. Întoarce lista de răspunsuri."""
    raspunsuri = []
    for enunt, *_ in FISA:
        a, op, b = enunt.split()
        a, b = int(a), int(b)
        if op == "×":
            k, n = a, b
            st, dr = k * (n // 100), k * (n % 100)
            direct = k * n
        else:
            st = (a // 100) + (b // 100 if op == "+" else -(b // 100))
            dr = (a % 100) + (b % 100 if op == "+" else -(b % 100))
            direct = a + b if op == "+" else a - b
        assert 0 <= dr, enunt  # fără împrumut peste tăietură pe fișă
        st, dr = st + dr // 100, dr % 100
        pe_bucati = int(f"{st}{dr:02d}")
        assert pe_bucati == direct, (enunt, pe_bucati, direct)
        raspunsuri.append(f"{enunt} = {direct}")
    return raspunsuri


if __name__ == "__main__":
    for r in verifica_fisa():
        print(r)
    n = "1.08 - "
    salveaza([pe_abac()], IESIRE / (n + "1 Pe abac, 3456 taiat in doua"))
    salveaza([adunarea()], IESIRE / (n + "2 Adunarea pe bucati, 3456 plus 2134"))
    salveaza([transportul()], IESIRE / (n + "3 Cand dreapta trece de 99"))
    salveaza([doua_locuri()], IESIRE / (n + "4 In dreapta stau mereu doua cifre"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, pe bucati"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
