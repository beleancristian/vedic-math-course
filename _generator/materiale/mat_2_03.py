"""Materialele de printat pentru ghidul 2.03 - Cu unu mai puțin (Înmulțirea cu 9, 99, 999 și cu numere terminate în 9).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_03.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.03 - Cu unu mai putin/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ,
                   dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 2"
          / "2.03 - Cu unu mai putin" / "Materiale")


def lat_text(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def text_colorat(d, xy, bucati, px, bold=True, ancora="mm"):
    """Text din bucăți de culori diferite, centrat pe xy (ancora "mm") sau pornind din xy (ancora "lm")."""
    total = sum(lat_text(t, px, bold) for t, _ in bucati)
    x = xy[0] - total / 2 if ancora == "mm" else xy[0]
    for t, col in bucati:
        text(d, (x, xy[1]), t, px, col, bold=bold, ancora="lm")
        x += lat_text(t, px, bold)


def cu_unu_mai_putin(a, m):
    """Stânga și dreapta, scrise cu cifrele lor, pentru a × m, unde m e 9, 99 sau 999."""
    n = len(str(m))
    stanga, dreapta = a - 1, 10 ** n - a
    assert stanga * 10 ** n + dreapta == a * m, (a, m)
    return str(stanga), str(dreapta).zfill(n)


def pasi(d, x, y, randuri, pas=290):
    """(eticheta mică, rândul mare, culoarea rândului mare), unul sub altul."""
    for mic, mare, col in randuri:
        text(d, (x, y), mic, 58, GRI, ancora="lm")
        text(d, (x, y + 105), mare, 96, col, bold=True, ancora="lm")
        y += pas


def tabla_lui_9():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Tabla lui 9, cu unu mai puțin", 120, MOV, bold=True)
    text(d, (1754, 300), "Prima cifră: numărul cu unu mai puțin. A doua: perechea lui până la 10.", 60, GRI)
    y = 520
    for k in range(2, 10):
        if k == 7:
            dreptunghi(d, (330, y - 95), (1480, y + 95), ROZ, GRI_DESCHIS, 6, 30)
        text_colorat(d, (430, y), [(f"{k} × 9 = ", MOV), (str(k - 1), ROZ), (str(10 - k), TURCOAZ)], 110, ancora="lm")
        y += 235
    linie(d, (1750, 480), (1750, 2200), GRI_DESCHIS, 8)
    text_colorat(d, (2600, 580), [("7 × 9 = ", MOV), ("6", ROZ), ("3", TURCOAZ)], 200)
    pasi(d, 2000, 860, [
        ("stânga: 7 cu unu mai puțin", "7 − 1 = 6", ROZ),
        ("dreapta: perechea lui 7 până la 10", "10 − 7 = 3", TURCOAZ),
        ("lipești:", "63", MOV),
    ], pas=330)
    text(d, (2000, 1960), "Cele două cifre fac mereu 9: 6 + 3 = 9.", 60, MOV, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def cutie(d, cx, y0, y1, t, col, px=230, lat=520):
    dreptunghi(d, (cx - lat / 2, y0), (cx + lat / 2, y1), col, None, 10, 40)
    text(d, (cx, (y0 + y1) / 2), t, px, col, bold=True)


def stanga_dreapta():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "87 × 99: stânga și dreapta", 120, MOV, bold=True)
    text(d, (1754, 300), "Nu înmulțim nimic: scădem 1 și citim cât lipsește până la 100", 64, GRI)
    text(d, (1754, 560), "87 × 99", 200, MOV, bold=True)
    xs, xd = 1150, 2350
    text(d, (xs, 810), "87 − 1", 90, ROZ, bold=True)
    text(d, (xd, 810), "87 până la 100", 90, TURCOAZ, bold=True)
    cutie(d, xs, 900, 1300, "86", ROZ)
    cutie(d, xd, 900, 1300, "13", TURCOAZ)
    text(d, (xs, 1380), "cu unu mai puțin", 58, GRI)
    text(d, (xd, 1380), "cât lipsește până la 100", 58, GRI)
    text(d, (1560, 1700), "lipești:", 64, GRI, ancora="rm")
    text(d, (1620, 1700), "8613", 250, MOV, bold=True, ancora="lm")
    text(d, (1754, 2060), "Verificare: 86 + 13 = 99", 72, MOV, bold=True)
    text(d, (1754, 2190), "În dreapta stau două cifre, câți de 9 are 99.", 60, PORTOCALIU)
    subsol(d, 3508, 2480)
    return img


def suta_imprumutata():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "De ce merge: suta împrumutată", 120, MOV, bold=True)
    text(d, (1754, 300), "99 e cu unu mai puțin decât 100", 64, GRI)
    x = 200
    randuri = [
        ("87 × 100 = 8700", MOV, 100, True),
        ("Am pus un 87 în plus. Îl scot.", GRI, 60, False),
        ("", MOV, 30, False),
        ("8700 = 86 de sute și încă o sută", MOV, 76, True),
        ("", MOV, 30, False),
        ("Din suta aceasta scot 87.", ROZ, 76, True),
        ("Rămân 13.", TURCOAZ, 76, True),
        ("", MOV, 40, False),
        ("86 de sute și 13:", MOV, 76, False),
        ("", MOV, 50, False),
        ("8613", MOV, 200, True),
    ]
    y = 560
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.6)
    # suta împrumutată: 100 de pătrățele, 87 scoase, 13 rămase
    lat, gx, gy = 120, 2020, 520
    for i in range(100):
        cx, cy = gx + (i % 10) * lat, gy + (i // 10) * lat
        if i < 87:
            dreptunghi(d, (cx + 6, cy + 6), (cx + lat - 6, cy + lat - 6), ROZ, ROZ, 3, 12)
            linie(d, (cx + 30, cy + 30), (cx + lat - 30, cy + lat - 30), ALB, 8)
            linie(d, (cx + 30, cy + lat - 30), (cx + lat - 30, cy + 30), ALB, 8)
        else:
            dreptunghi(d, (cx + 6, cy + 6), (cx + lat - 6, cy + lat - 6), TURCOAZ, None, 8, 12)
            text(d, (cx + lat / 2, cy + lat / 2), str(i - 86), 48, TURCOAZ, bold=True)
    yl = gy + 10 * lat + 110
    dreptunghi(d, (gx, yl - 35), (gx + 70, yl + 35), ROZ, ROZ, 3, 10)
    text(d, (gx + 100, yl), "87 scoase", 60, ROZ, bold=True, ancora="lm")
    dreptunghi(d, (gx + 620, yl - 35), (gx + 690, yl + 35), TURCOAZ, None, 8, 10)
    text(d, (gx + 720, yl), "13 rămase", 60, TURCOAZ, bold=True, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def panou(d, x0, problema, scris, a, m, nota):
    lat = 1030
    cx = x0 + lat / 2
    stanga, dreapta = cu_unu_mai_putin(a, m)
    dreptunghi(d, (x0, 430), (x0 + lat, 1960), GRI, None, 5, 40)
    text(d, (cx, 560), problema, 120, MOV, bold=True)
    text_colorat(d, (cx, 740), [("scriu ", GRI), (scris, MOV)], 80, bold=False)
    xs, xd = x0 + 260, x0 + 770
    cutie(d, xs, 860, 1110, stanga, ROZ, px=120, lat=400)
    cutie(d, xd, 860, 1110, dreapta, TURCOAZ, px=120, lat=400)
    tinta = "100" if m == 99 else "1000"
    text(d, (xs, 1170), "cu unu mai puțin", 44, GRI)
    text(d, (xd, 1170), f"până la {tinta}", 44, GRI)
    text(d, (cx, 1420), str(a * m), 150, MOV, bold=True)
    text(d, (cx, 1650), nota, 56, PORTOCALIU, bold=True)
    text(d, (cx, 1800), f"verific: {int(stanga)} + {int(dreapta)} = {m}", 52, GRI)


def zeroul_din_fata():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "La 999: trei cifre în dreapta", 120, MOV, bold=True)
    text(d, (1754, 300), "În dreapta stau atâtea cifre câți de 9 are înmulțitorul", 64, GRI)
    panou(d, 150, "763 × 999", "763", 763, 999, "trei de 9, trei cifre")
    panou(d, 1239, "47 × 999", "047", 47, 999, "pun un 0 în față")
    panou(d, 2328, "98 × 99", "98", 98, 99, "2 se scrie 02")
    text(d, (1754, 2160), "Stânga plus dreapta fac mereu 99 sau 999.", 68, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


FISA = [(87, 99), (83, 99), (38, 99), (91, 99), (25, 99), (97, 99), (8, 99), (412, 999), (36, 999)]


def celula(d, x0, y0, a, m, model=False):
    lat, inalt = 700, 830
    dreptunghi(d, (x0, y0), (x0 + lat, y0 + inalt), MOV if model else GRI, None, 8 if model else 5, 30)
    text(d, (x0 + lat / 2, y0 + 130), f"{a} × {m}", 110, MOV, bold=True)
    xs, xd = x0 + 190, x0 + 510
    for cx in (xs, xd):
        dreptunghi(d, (cx - 145, y0 + 260), (cx + 145, y0 + 420), GRI, None, 4, 18)
    text(d, (xs, y0 + 470), "stânga", 42, GRI)
    text(d, (xd, y0 + 470), "dreapta", 42, GRI)
    text(d, (x0 + 70, y0 + 660), "=", 90, MOV, bold=True)
    dreptunghi(d, (x0 + 140, y0 + 580), (x0 + lat - 40, y0 + 740), GRI, None, 4, 18)
    if model:
        stanga, dreapta = cu_unu_mai_putin(a, m)
        text(d, (xs, y0 + 340), stanga, 90, MOV, bold=True)
        text(d, (xd, y0 + 340), dreapta, 90, MOV, bold=True)
        text(d, (x0 + 400, y0 + 660), str(a * m), 100, MOV, bold=True)
        text(d, (x0 + 10, y0 - 40), "Model:", 44, MOV, bold=True, ancora="lm")


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Cu unu mai puțin", 110, MOV, bold=True)
    text(d, (140, 330), "Numele: ______________________", 60, MOV, ancora="lm")
    instructiuni = [
        "1. Stânga: numărul cu unu mai puțin. Dreapta: cât îi lipsește până la 100 sau 1000.",
        "2. În dreapta stau atâtea cifre câți de 9 ai: la 99 două, la 999 trei. 2 se scrie 02.",
        "3. Numărul e mai scurt decât nouarii? Pune-i un 0 în față: 36 se scrie 036.",
        "4. Verifică: stânga plus dreapta fac 99 sau 999.",
    ]
    for i, t in enumerate(instructiuni):
        text(d, (140, 450 + i * 70), t, 44, MOV, ancora="lm")
    for i, (a, m) in enumerate(FISA):
        x0 = 140 + (i % 3) * 760
        y0 = 800 + (i // 3) * 870
        celula(d, x0, y0, a, m, model=(i == 0))
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    for a, m in FISA:  # răspunsurile de pe fișă, calculate cu metoda și comparate cu produsul
        s, dr = cu_unu_mai_putin(a, m)
        print(f"{a} × {m}: stânga {s}, dreapta {dr}, rezultat {a * m}")
    n = "2.03 - "
    salveaza([tabla_lui_9()], IESIRE / (n + "1 Tabla lui 9, cu unu mai putin"))
    salveaza([stanga_dreapta()], IESIRE / (n + "2 87 ori 99, stanga si dreapta"))
    salveaza([suta_imprumutata()], IESIRE / (n + "3 De ce merge, suta imprumutata"))
    salveaza([zeroul_din_fata()], IESIRE / (n + "4 La 999, trei cifre in dreapta"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, cu unu mai putin"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
