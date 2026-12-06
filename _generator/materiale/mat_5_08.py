"""Materialele de printat pentru ghidul 5.08 - Codul numeric vedic (Katapayadi), „Cuvinte care ascund numere”.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_5_08.py``.
Scrie în `Ghiduri de predare/Treapta 5/5.08 - Cuvinte care ascund numere/Materiale/`.

Manrope nu are literele cu punct (ṭ, ḍ, ṇ, ṣ dedesubt; ṅ deasupra). Le scriem ca literă simplă
și desenăm punctul noi, ca transcrierea de pe hârtie să fie aceeași cu cea din exerciții.
ś, ñ, ā, ī, ū există în font și se scriu direct.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   abac, cerc, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 5"
          / "5.08 - Cuvinte care ascund numere" / "Materiale")

PUNCT_JOS = {"ṭ": "t", "ḍ": "d", "ṇ": "n", "ṣ": "s"}
PUNCT_SUS = {"ṅ": "n"}

TABEL = [
    (1, ["ka", "ṭa", "pa", "ya"]),
    (2, ["kha", "ṭha", "pha", "ra"]),
    (3, ["ga", "ḍa", "ba", "la"]),
    (4, ["gha", "ḍha", "bha", "va"]),
    (5, ["ṅa", "ṇa", "ma", "śa"]),
    (6, ["ca", "ta", "ṣa"]),
    (7, ["cha", "tha", "sa"]),
    (8, ["ja", "da", "ha"]),
    (9, ["jha", "dha"]),
    (0, ["ña", "na"]),
]


def cu_puncte(d, xy, t, px, col=MOV, bold=True, ancora="mm"):
    """Ca `text`, dar desenează punctul de sub ṭ, ḍ, ṇ, ṣ și de deasupra lui ṅ."""
    f = font(px, bold)
    simplu = "".join(PUNCT_JOS.get(c, PUNCT_SUS.get(c, c)) for c in t)
    lat = f.getlength(simplu)
    x, y = xy[0] * S, xy[1] * S
    if ancora[0] == "m":
        x -= lat / 2
    elif ancora[0] == "r":
        x -= lat
    v = "l" + ancora[1]
    d.text((x, y), simplu, font=f, fill=col, anchor=v)
    baza = y + f.getbbox(simplu, anchor=v)[1] - f.getbbox(simplu, anchor="ls")[1]
    r = 0.075 * px * S
    inaltime_n = -f.getbbox("n", anchor="ls")[1]
    for i, c in enumerate(t):
        if c not in PUNCT_JOS and c not in PUNCT_SUS:
            continue
        cx = x + f.getlength(simplu[:i]) + f.getlength(simplu[i]) / 2
        cy = baza + 0.19 * px * S if c in PUNCT_JOS else baza - inaltime_n - 0.2 * px * S
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    return lat / S


def tabelul():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Cuvinte care ascund numere", 116, MOV, bold=True)
    text(d, (1754, 285), "Fiecare silabă ascunde o cifră. Te uiți doar la consoană.", 62, GRI)
    coloane = (170, 1800)
    for idx, (cifra, silabe) in enumerate(TABEL):
        col, rand = idx // 5, idx % 5
        x0, cy = coloane[col], 520 + rand * 250
        if rand % 2 == 0:
            dreptunghi(d, (x0 - 30, cy - 110), (x0 + 1570, cy + 110), GRI_DESCHIS, GRI_DESCHIS, 2, 40)
        cerc(d, (x0 + 95, cy), 88, MOV, MOV, 4)
        text(d, (x0 + 95, cy), str(cifra), 120, ALB, bold=True)
        for j, s in enumerate(silabe):
            cu_puncte(d, (x0 + 400 + j * 330, cy), s, 112, MOV)
    reguli = [
        ("Vocala nu contează:", "ma, mi, mo dau toate 5."),
        ("Consoana cu h e o singură literă:", "kha e 2."),
        ("Punctul contează:", "ta e 6, ṭa e 1."),
        ("La consoane lipite contează ultima:", "gya e ca ya, deci 1."),
        ("Citești de la stânga, ca pe abac:", "ma-ga-ra e 532."),
    ]
    y0 = 1840
    for i, (a, b) in enumerate(reguli):
        x = 170 if i < 3 else 1800
        y = y0 + (i % 3) * 150
        cerc(d, (x + 20, y), 16, ROZ, ROZ, 2)
        w = cu_puncte(d, (x + 70, y), a, 56, MOV, bold=True, ancora="lm")
        cu_puncte(d, (x + 70 + w + 24, y), b, 56, MOV, bold=False, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Pe abac: ma-ga-ra ascunde 532", 116, MOV, bold=True)
    x0, y0 = 600, 560
    abac(d, x0, y0, (5, 3, 2), "532")
    for i, s in enumerate(("ma", "ga", "ra")):
        text(d, (x0 + 220 + i * 320, y0 - 110), s, 110, ROZ, bold=True)
    x = 2150
    randuri = [
        ("ma dă 5", MOV, 110, True),
        ("ga dă 3", MOV, 110, True),
        ("ra dă 2", MOV, 110, True),
    ]
    y = 800
    for t, col, px, b in randuri:
        text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += 200
    text(d, (x, y + 60), "O silabă, o tijă.", 76, ROZ, bold=True, ancora="lm")
    text(d, (x, y + 180), "Citești de la stânga,", 64, GRI, ancora="lm")
    text(d, (x, y + 270), "de la tija cea mai mare.", 64, GRI, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Mesajul secret", 110, MOV, bold=True)
    text(d, (160, 350), "Numele: ______________________", 60, MOV, ancora="lm")

    text(d, (160, 510), "1. Ce număr ascunde fiecare cuvânt?", 64, MOV, bold=True, ancora="lm")
    cuvinte = ["la-ya-ma", "sa-pa-ta", "bha-ra-ka", "ṭa-na-ga", "dhi-ṇo-kha", "ḍa-ta-ṣu", "ka-ndo-ma"]
    for i, c in enumerate(cuvinte):
        x = 200 if i < 4 else 1340
        y = 650 + (i % 4) * 140
        w = cu_puncte(d, (x, y), f"{chr(97 + i)})  {c}", 68, MOV, bold=False, ancora="lm")
        text(d, (x + w + 30, y), "________", 68, GRI, ancora="lm")
    text(d, (1340, 650 + 3 * 140), "(la nd contează ultima)", 46, GRI, ancora="lm")

    text(d, (160, 1330), "2. Scrie cu silabe din tabel:", 64, MOV, bold=True, ancora="lm")
    cerinte = ["a)  vârsta ta", "b)  2026", "c)  90", "d)  un număr al tău, pentru vecin"]
    for i, c in enumerate(cerinte):
        y = 1470 + i * 150
        text(d, (200, y), c, 64, MOV, ancora="lm")
        linie(d, (1440, y + 30), (2300, y + 30), GRI, 4)

    text(d, (160, 2180), "3. Numărul 739 a fost scris sa-la-ja.", 64, MOV, bold=True, ancora="lm")
    text(d, (200, 2300), "Care silabă e greșită? ________", 64, MOV, ancora="lm")
    text(d, (200, 2420), "Cum ar trebui scrisă? ________", 64, MOV, ancora="lm")

    text(d, (160, 2650), "4. Provocare: la-ya + pa-ra", 64, MOV, bold=True, ancora="lm")
    text(d, (200, 2780), "Cât face, în cifre? ________", 64, MOV, ancora="lm")
    text(d, (200, 2900), "Și cu silabe? ________", 64, MOV, ancora="lm")
    text(d, (200, 3050), "Poți verifica pe abac.", 52, GRI, ancora="lm")
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "5.08 - "
    salveaza([tabelul()], IESIRE / (n + "1 Tabelul codului"))
    salveaza([pe_abac()], IESIRE / (n + "2 Pe abac, ma-ga-ra ascunde 532"))
    salveaza([fisa_copilului()], IESIRE / (n + "3 Fisa copilului, mesajul secret"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
