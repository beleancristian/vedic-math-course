"""Materialele de printat pentru ghidul 4.10 - Cuburi și rădăcini cubice.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_4_10.py``.
Scrie în `Ghiduri de predare/Treapta 4/
4.10 - Cuburile numerelor apropiate de baza si radacina cubica a cuburilor perfecte/Materiale/`.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 4"
          / "4.10 - Cuburi si radacini cubice" / "Materiale")

# ultima cifră a cubului -> ultima cifră a rădăcinii
ULTIMA = {1: 1, 2: 8, 3: 7, 4: 4, 5: 5, 6: 6, 7: 3, 8: 2, 9: 9, 0: 0}


def lat_text(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def text_colorat(d, xy, bucati, px, bold=True, ancora="m"):
    """Text din bucăți colorate: [("12", TURCOAZ), ("16", MOV), ("7", ROZ)]. ancora: m (centrat), l sau r."""
    total = sum(lat_text(t, px, bold) for t, _ in bucati)
    x = {"m": xy[0] - total / 2, "l": xy[0], "r": xy[0] - total}[ancora]
    for t, col in bucati:
        text(d, (x, xy[1]), t, px, col, bold=bold, ancora="lm")
        x += lat_text(t, px, bold)
    return x


def radical3(d, x, y, numar, px, col=MOV, col_numar=None):
    """Rădăcina cubică desenată (fontul n-are ∛): semnul, un 3 mic în colț și bara peste număr.

    numar: text simplu sau listă de bucăți colorate. Întoarce x-ul de la capătul barei.
    """
    g = px * 0.075
    bucati = numar if isinstance(numar, list) else [(numar, col_numar or col)]
    lat = sum(lat_text(t, px) for t, _ in bucati)
    p = [(x, y + 0.08 * px), (x + 0.13 * px, y + 0.0 * px), (x + 0.32 * px, y + 0.5 * px),
         (x + 0.56 * px, y - 0.55 * px), (x + 0.72 * px + lat + 0.08 * px, y - 0.55 * px)]
    for a, b in zip(p, p[1:]):
        linie(d, a, b, col, g)
    text(d, (x + 0.12 * px, y - 0.2 * px), "3", px * 0.38, col, bold=True)
    text_colorat(d, (x + 0.70 * px, y + 0.02 * px), bucati, px, ancora="l")
    return x + 0.80 * px + lat


def sageata(d, a, b, col, grosime=12, varf=50):
    linie(d, a, b, col, grosime)
    ung = math.atan2(b[1] - a[1], b[0] - a[0])
    p1 = (b[0] - varf * math.cos(ung - 0.45), b[1] - varf * math.sin(ung - 0.45))
    p2 = (b[0] - varf * math.cos(ung + 0.45), b[1] - varf * math.sin(ung + 0.45))
    d.polygon([(b[0] * S, b[1] * S), (p1[0] * S, p1[1] * S), (p2[0] * S, p2[1] * S)], fill=col)


# 1. Tabelul cuburilor și ultima cifră

def tabelul_cuburilor():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Cuburile de la 1 la 10", 120, MOV, bold=True)
    text(d, (1754, 300), "Cubul: numărul înmulțit cu el însuși de trei ori", 64, GRI)
    # stânga: tabelul, cu ultima cifră a cubului în roz
    x_n, x_cub, y0, pas = 430, 1330, 520, 172
    text(d, (x_n, y0 - 20), "numărul", 52, GRI)
    text(d, (x_cub, y0 - 20), "cubul", 52, GRI, ancora="rm")
    linie(d, (250, y0 + 40), (1400, y0 + 40), GRI_DESCHIS, 6)
    for n in range(1, 11):
        y = y0 + 40 + (n - 0.5) * pas
        if n % 2 == 0:
            dreptunghi(d, (250, y - pas / 2 + 8), (1400, y + pas / 2 - 8), GRI_DESCHIS, GRI_DESCHIS, 2, 20)
        text(d, (x_n, y), f"{n}³", 96, MOV, bold=True)
        c = str(n ** 3)
        text_colorat(d, (x_cub, y), [(c[:-1], MOV), (c[-1], ROZ)], 96, ancora="r")
    # dreapta: ultima cifră
    xs = [1750 + i * 172 for i in range(10)]
    cifre = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
    ys, yj = 820, 1480
    text(d, (2524, 560), "Ultima cifră", 90, MOV, bold=True)
    text(d, (xs[0] - 60, ys - 130), "cubul se termină în", 52, GRI, ancora="lm")
    text(d, (xs[0] - 60, yj + 140), "rădăcina se termină în", 52, GRI, ancora="lm")
    culori = {2: PORTOCALIU, 8: PORTOCALIU, 3: TURCOAZ, 7: TURCOAZ}
    for i, k in enumerate(cifre):
        j = cifre.index(ULTIMA[k])
        col = culori.get(k, GRI)
        linie(d, (xs[i], ys + 75), (xs[j], yj - 75), col, 14 if k in culori else 8)
    for i, k in enumerate(cifre):
        col = culori.get(k, MOV)
        text(d, (xs[i], ys), str(k), 110, col, bold=True)
        text(d, (xs[i], yj), str(k), 110, col, bold=True)
    text(d, (1690, 1830), "1, 4, 5, 6, 9 și 0 stau pe loc.", 70, MOV, bold=True, ancora="lm")
    text_colorat(d, (1690, 1960), [("2 cu 8", PORTOCALIU), (" și ", MOV), ("3 cu 7", TURCOAZ),
                                   (" își schimbă locul:", MOV)], 70, ancora="l")
    text(d, (1690, 2080), "sunt perechile care fac 10.", 70, MOV, bold=True, ancora="lm")
    text(d, (1690, 2200), "Fiecare cifră apare o singură dată: nu e nimic de ales.", 52, GRI, ancora="lm")
    subsol(d, 3508, 2480)
    return img


# 2. Rădăcina cubică din două priviri

def radacina_din_doua_priviri():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Rădăcina cubică din două priviri", 120, MOV, bold=True)
    x_fin = radical3(d, 1150, 470, [("12", TURCOAZ), (" ", MOV), ("16", MOV), ("7", ROZ)], 210)
    text(d, (x_fin + 40, 475), "= ?", 190, GRI, bold=True, ancora="lm")
    # tăietura după primele cifre: ultimele trei cifre se taie
    x12 = 1150 + 0.70 * 210 + lat_text("12", 210) + lat_text(" ", 210) / 2
    linie(d, (x12, 330), (x12, 620), ROZ, 10)
    text(d, (x12, 680), "tai ultimele trei cifre", 48, ROZ)
    # prima privire
    xa, xb, y1 = 260, 1870, 860
    dreptunghi(d, (xa - 40, y1 - 90), (xa + 1480, y1 + 900), TURCOAZ, None, 8, 40)
    text(d, (xa + 40, y1), "1. Partea din față: 12", 76, TURCOAZ, bold=True, ancora="lm")
    text(d, (xa + 40, y1 + 170), "2³ = 8     încape în 12", 70, MOV, bold=True, ancora="lm")
    text(d, (xa + 40, y1 + 290), "3³ = 27   e prea mare", 70, GRI, bold=True, ancora="lm")
    text(d, (xa + 40, y1 + 450), "Rădăcina începe cu 2.", 76, TURCOAZ, bold=True, ancora="lm")
    text(d, (xa + 40, y1 + 620), "20³ = 8000 și 30³ = 27000,", 56, GRI, ancora="lm")
    text(d, (xa + 40, y1 + 710), "iar 12167 e între ele:", 56, GRI, ancora="lm")
    text(d, (xa + 40, y1 + 800), "rădăcina e douăzeci și ceva.", 56, GRI, ancora="lm")
    # a doua privire
    dreptunghi(d, (xb - 40, y1 - 90), (xb + 1420, y1 + 900), ROZ, None, 8, 40)
    text(d, (xb + 40, y1), "2. Ultima cifră: 7", 76, ROZ, bold=True, ancora="lm")
    text(d, (xb + 40, y1 + 170), "3³ = 27  se termină în 7", 70, MOV, bold=True, ancora="lm")
    text(d, (xb + 40, y1 + 290), "e singurul, din tabel", 56, GRI, ancora="lm")
    text(d, (xb + 40, y1 + 450), "Rădăcina se termină în 3.", 76, ROZ, bold=True, ancora="lm")
    text(d, (xb + 40, y1 + 620), "3 și 7 își schimbă locul,", 56, GRI, ancora="lm")
    text(d, (xb + 40, y1 + 710), "ca 2 și 8.", 56, GRI, ancora="lm")
    # rezultatul
    x_fin = radical3(d, 1050, 2110, "12167", 150)
    text_colorat(d, (x_fin + 30, 2115), [("= ", MOV), ("2", TURCOAZ), ("3", ROZ)], 150, ancora="l")
    text(d, (2320, 2115), "verificare: 23³ = 12167", 56, GRI, ancora="lm")
    subsol(d, 3508, 2480)
    return img


# 3 și 4. Cubul aproape de 100, în trei camere

def camere(d, y, bucati, lat=620, inalt=300, x_start=None, etichete=("stânga", "mijloc", "dreapta")):
    """Trei camere una lângă alta. bucati: [(text, culoare), ...] câte una pe cameră."""
    spatiu = 60
    total = 3 * lat + 2 * spatiu
    x = x_start if x_start is not None else 1754 - total / 2
    for (t, col), et in zip(bucati, etichete):
        dreptunghi(d, (x, y), (x + lat, y + inalt), col, None, 10, 36)
        text(d, (x + lat / 2, y + inalt / 2), t, 170, col, bold=True)
        text(d, (x + lat / 2, y - 55), et, 52, GRI)
        x += lat + spatiu


def cubul_in_trei_camere():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "103³ în trei camere", 120, MOV, bold=True)
    text(d, (1754, 280), "103 e cu 3 peste 100. Lucrăm doar cu 3.", 64, GRI)
    camere(d, 470, [("109", TURCOAZ), ("27", PORTOCALIU), ("27", ROZ)])
    xs = [1754 - 680, 1754, 1754 + 680]
    randuri = [
        (TURCOAZ, "numărul + de două ori 3", "103 + 6 = 109"),
        (PORTOCALIU, "de trei ori pătratul lui 3", "3 × 9 = 27"),
        (ROZ, "cubul lui 3", "3 × 3 × 3 = 27"),
    ]
    for x, (col, mic, mare) in zip(xs, randuri):
        text(d, (x, 900), mic, 54, GRI)
        text(d, (x, 1010), mare, 84, col, bold=True)
    text(d, (1754, 1230), "La 100, mijlocul și dreapta au câte două cifre.", 64, MOV)
    x_st = 1754 - lat_text("1092727", 200) / 2
    text(d, (x_st - 50, 1480), "lipești:", 64, GRI, ancora="rm")
    text_colorat(d, (1754, 1480), [("109", TURCOAZ), ("27", PORTOCALIU), ("27", ROZ)], 200)
    # comparația cu pătratul
    dreptunghi(d, (330, 1740), (3178, 2230), GRI_DESCHIS, None, 6, 36)
    text(d, (420, 1840), "Pătratul avea două camere:", 60, GRI, ancora="lm")
    text_colorat(d, (1400, 1840), [("103² = ", MOV), ("106", TURCOAZ), (" | ", GRI), ("09", ROZ),
                                   ("  adică 10609", MOV)], 70, ancora="l")
    text(d, (420, 2000), "Cubul are trei:", 60, GRI, ancora="lm")
    text_colorat(d, (1400, 2000), [("103³ = ", MOV), ("109", TURCOAZ), (" | ", GRI), ("27", PORTOCALIU),
                                   (" | ", GRI), ("27", ROZ), ("  adică 1092727", MOV)], 70, ancora="l")
    text(d, (420, 2140), "În stânga, abaterea se adună de două ori, nu o dată.", 56, TURCOAZ, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def sub_100_si_transport():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Pentru copiii rapizi: sub 100 și camera prea plină", 100, MOV, bold=True)
    # stânga: 98³
    xa, xb, y0 = 200, 1830, 360
    for x0 in (xa, xb):
        dreptunghi(d, (x0, y0), (x0 + 1480, y0 + 1920), GRI_DESCHIS, None, 6, 40)
    cx = xa + 740
    text(d, (cx, y0 + 110), "98³: 98 e cu 2 sub 100", 76, MOV, bold=True)
    mini = [("94", TURCOAZ), ("12", PORTOCALIU), ("−8", ROZ)]
    mx = [cx - 470, cx, cx + 470]
    for x, (t, col), et in zip(mx, mini, ("stânga", "mijloc", "dreapta")):
        dreptunghi(d, (x - 200, y0 + 300), (x + 200, y0 + 520), col, None, 8, 30)
        text(d, (x, y0 + 410), t, 120, col, bold=True)
        text(d, (x, y0 + 255), et, 46, GRI)
    text(d, (xa + 80, y0 + 660), "stânga: 98 − 4 = 94", 62, TURCOAZ, bold=True, ancora="lm")
    text(d, (xa + 80, y0 + 770), "mijloc: 3 × 4 = 12, mereu cu plus", 62, PORTOCALIU, bold=True, ancora="lm")
    text(d, (xa + 80, y0 + 880), "dreapta: 2 × 2 × 2 = 8, cu minus", 62, ROZ, bold=True, ancora="lm")
    text(d, (xa + 80, y0 + 1060), "Lipești stânga și mijlocul,", 58, MOV, ancora="lm")
    text(d, (xa + 80, y0 + 1150), "pui două zerouri și scazi dreapta:", 58, MOV, ancora="lm")
    text_colorat(d, (cx, y0 + 1350), [("9412", MOV), ("00", GRI), (" − ", MOV), ("8", ROZ)], 120)
    text(d, (cx, y0 + 1560), "= 941192", 130, MOV, bold=True)
    text(d, (cx, y0 + 1780), "Se termină ca 8 × 8 × 8 = 512, în 2.", 50, GRI)
    # dreapta: 105³
    cx = xb + 740
    text(d, (cx, y0 + 110), "105³: camera prea plină", 76, MOV, bold=True)
    mini = [("115", TURCOAZ), ("75", PORTOCALIU), ("125", ROZ)]
    for x, (t, col), et in zip([cx - 470, cx, cx + 470], mini, ("stânga", "mijloc", "dreapta")):
        dreptunghi(d, (x - 200, y0 + 300), (x + 200, y0 + 520), col, None, 8, 30)
        text(d, (x, y0 + 410), t, 120, col, bold=True)
        text(d, (x, y0 + 255), et, 46, GRI)
    text(d, (xb + 80, y0 + 660), "stânga: 105 + 10 = 115", 62, TURCOAZ, bold=True, ancora="lm")
    text(d, (xb + 80, y0 + 770), "mijloc: 3 × 25 = 75", 62, PORTOCALIU, bold=True, ancora="lm")
    text(d, (xb + 80, y0 + 880), "dreapta: 5 × 5 × 5 = 125", 62, ROZ, bold=True, ancora="lm")
    text(d, (xb + 80, y0 + 1060), "În dreapta au loc două cifre.", 58, MOV, ancora="lm")
    text(d, (xb + 80, y0 + 1150), "1 trece în mijloc: 75 + 1 = 76.", 58, MOV, ancora="lm")
    text_colorat(d, (cx, y0 + 1350), [("115", TURCOAZ), (" | ", GRI), ("76", PORTOCALIU), (" | ", GRI),
                                     ("25", ROZ)], 120)
    text(d, (cx, y0 + 1560), "= 1157625", 130, MOV, bold=True)
    text(d, (cx, y0 + 1780), "Ca la pătrat: ce nu încape trece la stânga.", 50, GRI)
    subsol(d, 3508, 2480)
    return img


# 5. Fișa copilului

FISA_RADACINI = [23, 17, 34, 22, 47, 56, 85]   # primul e modelul
FISA_CUBURI = [103, 101, 104, 1002]            # primul e modelul


def casuta(d, x, y, lat, inalt, t=None, px=70):
    dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 16)
    if t is not None:
        text(d, (x + lat / 2, y + inalt / 2), t, px, MOV, bold=True)


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 160), "Cuburi și rădăcini cubice", 100, MOV, bold=True)
    text(d, (140, 290), "Numele: ______________________", 56, MOV, ancora="lm")
    # 1. tabelul cuburilor
    text(d, (140, 410), "1. Scrie cuburile. Model: 2³ = 2 × 2 × 2 = 8", 50, MOV, bold=True, ancora="lm")
    lat, x0 = 218, 150
    for i in range(10):
        x = x0 + i * lat
        casuta(d, x, 470, lat, 110, f"{i + 1}³", 60)
        casuta(d, x, 580, lat, 130, "8" if i == 1 else None, 64)
    # 2. ultima cifră
    text(d, (140, 800), "2. Uită-te la ultima cifră a cuburilor și completează.", 50, MOV, bold=True, ancora="lm")
    text(d, (150, 875), "cubul se termină în", 40, GRI, ancora="lm")
    text(d, (150, 1195), "rădăcina se termină în", 40, GRI, ancora="lm")
    for i, k in enumerate([1, 2, 3, 4, 5, 6, 7, 8, 9, 0]):
        x = x0 + i * lat
        casuta(d, x, 910, lat, 110, str(k), 64)
        casuta(d, x, 1020, lat, 130, None)
    # 3. rădăcinile
    text(d, (140, 1300), "3. Rădăcina cubică din două priviri. Primul rând e modelul.", 50, MOV, bold=True, ancora="lm")
    antet = ["partea din față", "prima cifră", "ultima cifră", "rădăcina"]
    xs = [900, 1260, 1620, 1980]
    for x, t in zip(xs, antet):
        text(d, (x + 150, 1375), t, 36, GRI)
    for r, n in enumerate(FISA_RADACINI):
        y = 1420 + r * 150
        radical3(d, 170, y + 62, str(n ** 3), 78)
        model = r == 0
        valori = [str(n ** 3 // 1000), str(n // 10), str(n % 10), str(n)] if model else [None] * 4
        for x, v in zip(xs, valori):
            casuta(d, x, y, 300, 124, v, 64)
    text(d, (140, 1420 + 7 * 150 + 20), "Model: tai ultimele trei cifre din 12167, rămâne 12. 8 încape în 12, deci 2. 7 vine de la 3.",
         36, GRI, ancora="lm")
    # 4. cuburile peste 100
    y4 = 2580
    text(d, (140, y4), "4. Cubul în trei camere. Primul rând e modelul.", 50, MOV, bold=True, ancora="lm")
    text(d, (140, y4 + 70), "La 100, mijlocul și dreapta au câte două cifre (3 se scrie 03). La 1000, câte trei (003).",
         36, GRI, ancora="lm")
    antet = ["stânga", "mijloc", "dreapta", "cubul"]
    xs = [620, 950, 1280, 1680]
    lat_c = [300, 300, 300, 660]
    for x, l, t in zip(xs, lat_c, antet):
        text(d, (x + l / 2, y4 + 150), t, 36, GRI)
    for r, n in enumerate(FISA_CUBURI):
        y = y4 + 190 + r * 150
        text(d, (180, y + 62), f"{n}³", 80, MOV, bold=True, ancora="lm")
        if r == 0:
            valori = ["109", "27", "27", "1092727"]
        else:
            valori = [None] * 4
        for x, l, v in zip(xs, lat_c, valori):
            casuta(d, x, y, l, 124, v, 64)
    subsol(d, 2480, 3508)
    return img


# 6. Cartonașele pentru „Poștașul cuburilor”

CARTONASE = [12, 13, 14, 15, 16, 17, 18, 19, 21, 23, 24, 26, 28, 29, 31, 33, 35, 37,
             38, 42, 46, 49, 53, 57, 58, 61, 64, 66, 69, 72, 75, 78, 83, 86, 91, 97]


def cartonase_mari(numere):
    """18 cartonașe pe pagină (3 × 6), cu număr mare, ca să se vadă de peste masă."""
    pagini = []
    lat, inalt, spatiu, mx, my = 720, 480, 40, 140, 170
    for start in range(0, len(numere), 18):
        img, d = pagina(A4_PORT)
        for i, n in enumerate(numere[start:start + 18]):
            x = mx + (i % 3) * (lat + spatiu)
            y = my + (i // 3) * (inalt + spatiu)
            dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
            c = str(n ** 3)
            px = 170 if len(c) <= 5 else 150
            text(d, (x + lat / 2, y + inalt / 2 - 40), c, px, MOV, bold=True)
            # linia de sub număr arată unde e josul
            linie(d, (x + lat * 0.3, y + inalt / 2 + 125), (x + lat * 0.7, y + inalt / 2 + 125), MOV, 12)
        text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
        pagini.append(img)
    return pagini


def lista_postasului(numere):
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Lista poștașului", 100, MOV, bold=True)
    text(d, (1240, 300), "Cubul de pe cartonaș și rădăcina lui, în ordine crescătoare", 48, GRI)
    ordonate = sorted(numere)
    pe_col = math.ceil(len(ordonate) / 2)
    for i, n in enumerate(ordonate):
        x = 380 + (i // pe_col) * 1000
        y = 470 + (i % pe_col) * 160
        if (i % pe_col) % 2 == 0:
            dreptunghi(d, (x - 120, y - 70), (x + 820, y + 70), GRI_DESCHIS, GRI_DESCHIS, 2, 20)
        text(d, (x + 380, y), str(n ** 3), 80, MOV, bold=True, ancora="rm")
        text(d, (x + 470, y), "→", 70, GRI, bold=True)
        text(d, (x + 560, y), str(n), 80, ROZ, bold=True, ancora="lm")
    text(d, (1240, 3380), "Lista stă la poștaș. Poștașul nu răspunde la cartonașul pe care îl întoarce.", 40, GRI)
    return img


if __name__ == "__main__":
    # verificări: tabelul ultimei cifre, fișa, cartonașele
    for k, r in ULTIMA.items():
        assert r ** 3 % 10 == k
    for n in FISA_CUBURI:
        b = 1000 if n > 999 else 100
        a = n - b
        z = 3 if b == 1000 else 2
        st, mij, dr = n + 2 * a, 3 * a * a, a ** 3
        assert mij < 10 ** z and dr < 10 ** z, n
        assert int(f"{st}{mij:0{z}d}{dr:0{z}d}") == n ** 3, n
        print(f"{n}³ = {n ** 3}   ({st} | {mij:0{z}d} | {dr:0{z}d})")
    for n in FISA_RADACINI:
        assert (n ** 3 // 1000) >= (n // 10) ** 3 and (n ** 3 // 1000) < (n // 10 + 1) ** 3
        print(f"∛{n ** 3} = {n}")
    assert len(set(CARTONASE)) == len(CARTONASE) == 36 and all(n % 10 for n in CARTONASE)
    assert sorted({n ** 3 % 10 for n in CARTONASE}) == list(range(1, 10))
    n = "4.10 - "
    salveaza([tabelul_cuburilor()], IESIRE / (n + "1 Cuburile de la 1 la 10"))
    salveaza([radacina_din_doua_priviri()], IESIRE / (n + "2 Radacina cubica din doua priviri"))
    salveaza([cubul_in_trei_camere()], IESIRE / (n + "3 103 la cub in trei camere"))
    salveaza([sub_100_si_transport()], IESIRE / (n + "4 Sub 100 si camera prea plina"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, cuburi si radacini cubice"))
    salveaza(cartonase_mari(CARTONASE) + [lista_postasului(CARTONASE)],
             IESIRE / (n + "6 Cartonase pentru jocul Postasul cuburilor"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
