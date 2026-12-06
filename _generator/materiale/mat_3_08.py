"""Materialele de printat pentru ghidul 3.08 - Regulile de divizibilitate (pentru copii: Se împarte sau nu?).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_3_08.py``.
Scrie în `Ghiduri de predare/Treapta 3/3.08 - Se imparte sau nu/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, TURCOAZ, VERDE,
                   cerc, dreptunghi, linie, pagina, punct_pe_cerc, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 3"
          / "3.08 - Se imparte sau nu" / "Materiale")


def plansa():
    """Toate regulile pe o pagină, pentru perete. Fiecare grupă are numele scris, nu doar culoarea."""
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Se împarte sau nu?", 130, MOV, bold=True)
    text(d, (1240, 320), "Afli fără să împarți", 64, GRI)
    grupe = [
        ("Ultima cifră", TURCOAZ, [
            ("2", ["Ultima cifră e pară: 0, 2, 4, 6, 8."]),
            ("5", ["Ultima cifră e 0 sau 5."]),
            ("10", ["Ultima cifră e 0."]),
        ]),
        ("Ultimele cifre", PORTOCALIU, [
            ("4", ["Ultimele două cifre se împart la 4.", "3516: te uiți la 16. Da."]),
            ("8", ["Ultimele trei cifre se împart la 8.", "Le înjumătățești de trei ori."]),
        ]),
        ("Suma cifrelor", MOV, [
            ("3", ["Suma cifrelor dă 3, 6 sau 9."]),
            ("9", ["Suma cifrelor dă 9.", "Restul la 9 e suma cifrelor (9 înseamnă 0)."]),
        ]),
        ("Două reguli deodată", VERDE, [
            ("6", ["Se împarte la 2 și la 3."]),
            ("12", ["Se împarte la 4 și la 3.", "Nu la 2 și la 6!"]),
        ]),
        ("Două echipe", ROZ, [
            ("11", ["Aduni cifrele din două în două:", "echipa unităților și echipa zecilor.",
                    "Sume egale sau cu 11 diferență: da."]),
        ]),
    ]
    y = 430
    for nume, col, randuri in grupe:
        h_rand = [max(190, 60 + 82 * len(linii)) for _, linii in randuri]
        inalt = 110 + sum(h_rand) + 20
        dreptunghi(d, (120, y), (2360, y + inalt), col, None, 8, 36)
        dreptunghi(d, (120, y), (2360, y + 100), col, col, 8, 36)
        dreptunghi(d, (124, y + 60), (2356, y + 100), col, col, 1, 0)
        text(d, (200, y + 52), nume, 60, ALB, bold=True, ancora="lm")
        yy = y + 110
        for (div, linii), h in zip(randuri, h_rand):
            cy = yy + h / 2
            cerc(d, (330, cy), 78, col, col, 4)
            text(d, (330, cy), div, 84 if len(div) == 1 else 70, ALB, bold=True)
            y_text = cy - 82 * (len(linii) - 1) / 2
            for i, t in enumerate(linii):
                text(d, (470, y_text + i * 82), t, 58, MOV, bold=(i == 0), ancora="lm")
            yy += h
        y += inalt + 36
    subsol(d, 2480, 3508)
    return img


def cifra_in_casuta(d, x, y, c, judecata, col):
    lat, inalt = 190, 250
    if judecata:
        dreptunghi(d, (x, y), (x + lat, y + inalt), col, None, 12, 24)
        text(d, (x + lat / 2, y + inalt / 2), c, 170, col, bold=True)
    else:
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI_DESCHIS, GRI_DESCHIS, 4, 24)
        text(d, (x + lat / 2, y + inalt / 2), c, 170, GRI, bold=False)


def ce_parte_conteaza():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Te uiți doar la capătul numărului", 116, MOV, bold=True)
    text(d, (1754, 300), "Partea gri se împarte oricum. Judeci doar cifrele din chenar.", 60, GRI)
    randuri = [
        ("la 2, 5, 10", "4736", 1, TURCOAZ, ["4730 sunt zeci.", "Zecile se împart oricum", "la 2, la 5 și la 10."]),
        ("la 4", "12376", 2, PORTOCALIU, ["12300 sunt sute.", "O sută se împarte la 4:", "100 = 4 × 25."]),
        ("la 8", "93536", 3, VERDE, ["93000 sunt mii.", "O mie se împarte la 8:", "1000 = 8 × 125."]),
    ]
    y = 470
    for eticheta, numar, cate, col, note in randuri:
        text(d, (160, y + 125), eticheta, 80, col, bold=True, ancora="lm")
        x = 700
        for i, c in enumerate(numar):
            cifra_in_casuta(d, x, y, c, i >= len(numar) - cate, col)
            x += 215
        for i, t in enumerate(note):
            text(d, (1900, y + 45 + i * 80), t, 60, MOV if i else col, bold=(i == 0), ancora="lm")
        y += 560
    text(d, (1754, 2200), "La 2, 5, 10: o cifră.   La 4: două cifre.   La 8: trei cifre.", 72, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def cercul_de_noua():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Cercul celor nouă puncte: 3, 6 și 9", 116, MOV, bold=True)
    text(d, (1754, 300), "Pe aceeași rază stau numerele cu aceeași sumă a cifrelor", 60, GRI)
    c = (1250, 1380)
    raze = (300, 520, 740, 960)
    for k in range(9):
        treime = k % 3 == 0
        linie(d, c, punct_pe_cerc(c, 1030, k, 9), (ROZ if k == 0 else TURCOAZ) if treime else GRI_DESCHIS,
              12 if treime else 6)
    for rr in raze:
        cerc(d, c, rr, GRI_DESCHIS, grosime=4)
    cerc(d, c, 18, MOV, MOV)
    for n in range(1, 37):
        rr = raze[(n - 1) // 9]
        p = punct_pe_cerc(c, rr, n, 9)
        if n % 9 == 0:
            cerc(d, p, 60, ROZ, ROZ, 4)
            text(d, p, str(n), 56, ALB, bold=True)
        elif n % 3 == 0:
            cerc(d, p, 60, TURCOAZ, TURCOAZ, 4)
            text(d, p, str(n), 56, ALB, bold=True)
        else:
            cerc(d, p, 60, ALB, ALB, 1)
            text(d, p, str(n), 56, MOV, bold=True)
    x = 2400
    randuri = [
        ("Sus, pe raza lui 9:", ROZ, 68, True),
        ("9, 18, 27, 36", ROZ, 68, True),
        ("se împart la 9.", MOV, 60, False),
        ("", MOV, 40, False),
        ("Pe razele 3, 6 și 9", TURCOAZ, 68, True),
        ("(din trei în trei)", GRI, 52, False),
        ("se împart la 3.", MOV, 60, False),
        ("", MOV, 40, False),
        ("Restul la 9 e raza", MOV, 60, True),
        ("pe care stă numărul.", MOV, 60, True),
        ("22 stă pe raza lui 4:", GRI, 56, False),
        ("22 = 18 + 4, restul 4.", GRI, 56, False),
    ]
    y = 560
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.6)
    subsol(d, 3508, 2480)
    return img


def echipe(d, x0, y0, numar, col_u=TURCOAZ, col_z=ROZ):
    """Cifrele numărului în căsuțe; echipa unităților are un cerc plin dedesubt, echipa zecilor un cerc gol."""
    n = len(numar)
    lat = 200
    for i, c in enumerate(numar):
        de_la_dreapta = n - 1 - i
        col = col_u if de_la_dreapta % 2 == 0 else col_z
        x = x0 + i * (lat + 20)
        dreptunghi(d, (x, y0), (x + lat, y0 + 240), col, None, 10, 24)
        text(d, (x + lat / 2, y0 + 120), c, 160, col, bold=True)
        if de_la_dreapta % 2 == 0:
            cerc(d, (x + lat / 2, y0 + 310), 30, col, col, 6)
        else:
            cerc(d, (x + lat / 2, y0 + 310), 30, col, ALB, 8)


def marcaj(d, x, y, t, px, col, b):
    """Rând de text; „*” în față pune cercul plin (echipa unităților), „o” cercul gol (echipa zecilor)."""
    if t[0] in "*o" and t[1:].startswith("echipa"):
        cerc(d, (x + 26, y), 26, col, col if t[0] == "*" else ALB, 7)
        text(d, (x + 80, y), t[1:], px, col, bold=b, ancora="lm")
    else:
        text(d, (x, y), t, px, col, bold=b, ancora="lm")


def unsprezece():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "La 11: două echipe de cifre", 116, MOV, bold=True)
    text(d, (1754, 285), "Pornești de la unități și iei cifrele din două în două", 60, GRI)
    for x in (120, 1804):
        dreptunghi(d, (x, 380), (x + 1584, 1950), GRI_DESCHIS, None, 8, 40)
    # stânga: se împarte 94292 la 11?
    text(d, (912, 480), "Se împarte 94292 la 11?", 76, MOV, bold=True)
    echipe(d, 912 - (5 * 220 - 20) / 2, 580, "94292")
    randuri_st = [
        ("*echipa unităților: 2 + 2 + 9 = 13", TURCOAZ, 64, True),
        ("oechipa zecilor: 9 + 4 = 13", ROZ, 64, True),
        ("", MOV, 40, False),
        ("Sume egale: se împarte la 11.", MOV, 64, True),
        ("", MOV, 30, False),
        ("Merge și când diferă cu 11:", GRI, 56, False),
        ("209: 9 + 2 = 11, iar 0. Da.", GRI, 56, False),
    ]
    y = 1080
    for t, col, px, b in randuri_st:
        if t:
            marcaj(d, 220, y, t, px, col, b)
        y += int(px * 1.75)
    # dreapta: restul lui 5372 la 11
    text(d, (2596, 480), "Restul lui 5372 la 11", 76, MOV, bold=True)
    echipe(d, 2596 - (4 * 220 - 20) / 2, 580, "5372")
    randuri_dr = [
        ("*echipa unităților: 2 + 3 = 5", TURCOAZ, 64, True),
        ("oechipa zecilor: 7 + 5 = 12", ROZ, 64, True),
        ("", MOV, 40, False),
        ("Din 5 nu pot scădea 12.", MOV, 60, False),
        ("Adaug 11: 5 + 11 = 16", MOV, 60, True),
        ("16 − 12 = 4", MOV, 60, True),
        ("Restul e 4.", ROZ, 72, True),
    ]
    y = 1080
    for t, col, px, b in randuri_dr:
        if t:
            marcaj(d, 1904, y, t, px, col, b)
        y += int(px * 1.75)
    text(d, (1754, 2130), "Scazi mereu: echipa unităților minus echipa zecilor.", 68, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def tabel(d, x0, y0, capete, randuri, lat_prima, lat_col, h_cap=150, h=150):
    x_col = [x0, x0 + lat_prima] + [x0 + lat_prima + lat_col * (i + 1) for i in range(len(capete))]
    y_jos = y0 + h_cap + h * len(randuri)
    dreptunghi(d, (x_col[0], y0), (x_col[-1], y_jos), MOV, None, 6, 16)
    linie(d, (x_col[0], y0 + h_cap), (x_col[-1], y0 + h_cap), MOV, 6)
    for xc in x_col[1:-1]:
        linie(d, (xc, y0), (xc, y_jos), GRI, 4)
    for j in range(1, len(randuri)):
        linie(d, (x_col[0], y0 + h_cap + j * h), (x_col[-1], y0 + h_cap + j * h), GRI_DESCHIS, 4)
    text(d, ((x_col[0] + x_col[1]) / 2, y0 + h_cap / 2), "Numărul", 54, MOV, bold=True)
    for i, cap in enumerate(capete):
        xm = (x_col[i + 1] + x_col[i + 2]) / 2
        linii = cap.split("\n")
        for k, t in enumerate(linii):
            text(d, (xm, y0 + h_cap / 2 + (k - (len(linii) - 1) / 2) * 56), t, 54 if len(linii) == 1 else 44, MOV, bold=True)
    for j, r in enumerate(randuri):
        text(d, ((x_col[0] + x_col[1]) / 2, y0 + h_cap + j * h + h / 2), r, 76, MOV, bold=True)
    return y_jos


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Se împarte sau nu?", 110, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 450), "Prima oră. Scrie da dacă se împarte exact, nu dacă nu.", 56, MOV, bold=True, ancora="lm")
    text(d, (160, 530), "Nu împarți: te uiți la ultimele cifre sau la suma cifrelor.", 50, GRI, ancora="lm")
    y = tabel(d, 140, 600, ["la 2", "la 5", "la 10", "la 3", "la 9", "la 4", "la 6", "la 12"],
              ["216", "745", "1050", "2534", "1716", "3780"], 380, 225)
    y += 130
    text(d, (160, y), "A doua oră. Scrie da sau nu, iar la rest, restul.", 56, MOV, bold=True, ancora="lm")
    y = tabel(d, 140, y + 70, ["la 8?", "la 11?", "restul\nla 9", "restul\nla 11"],
              ["7040", "2178", "56500", "6284", "12345"], 520, 400)
    y += 130
    text(d, (160, y), "Ce cifră lipsește?", 56, MOV, bold=True, ancora="lm")
    probleme = [("3_52 se împarte la 11:", "3 _ 52"), ("7_16 se împarte la 11:", "7 _ 16"),
                ("25_4 se împarte la 9:", "25 _ 4"), ("8_05 se împarte la 9:", "8 _ 05")]
    for i, (t, _) in enumerate(probleme):
        yy = y + 110 + i * 110
        text(d, (200, yy), t, 56, MOV, ancora="lm")
        text(d, (1300, yy), "cifra lipsă: ______", 56, GRI, ancora="lm")
    subsol(d, 2480, 3508)
    return img


POARTA = {2: "ultima cifră pară", 3: "suma cifrelor: 3, 6, 9", 4: "ultimele două cifre",
          5: "ultima cifră 0 sau 5", 6: "la 2 și la 3", 8: "ultimele trei cifre", 9: "suma cifrelor: 9",
          10: "ultima cifră 0", 11: "două echipe", 12: "la 4 și la 3"}
CULOARE = {2: TURCOAZ, 5: TURCOAZ, 10: TURCOAZ, 4: PORTOCALIU, 8: PORTOCALIU, 3: MOV, 9: MOV,
           6: VERDE, 12: VERDE, 11: ROZ}


def cartonase_porti():
    pagini = []
    porti = [2, 3, 4, 5, 9, 11, 6, 8, 10, 12]
    lat, inalt = 1060, 1000
    for start in range(0, len(porti), 6):
        img, d = pagina(A4_PORT)
        for i, p in enumerate(porti[start:start + 6]):
            x = 150 + (i % 2) * (lat + 60)
            y = 180 + (i // 2) * (inalt + 60)
            col = CULOARE[p]
            dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 40)
            text(d, (x + lat / 2, y + 130), "Poarta", 70, col, bold=True)
            text(d, (x + lat / 2, y + 470), str(p), 420, col, bold=True)
            # linia de sub număr arată unde e josul (6 și 9 nu se încurcă)
            linie(d, (x + lat * 0.3, y + 690), (x + lat * 0.7, y + 690), col, 16)
            text(d, (x + lat / 2, y + 850), POARTA[p], 56, MOV)
        text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
        pagini.append(img)
    return pagini


if __name__ == "__main__":
    n = "3.08 - "
    salveaza([plansa()], IESIRE / (n + "1 Plansa Se imparte sau nu"))
    salveaza([ce_parte_conteaza()], IESIRE / (n + "2 Te uiti doar la capat"))
    salveaza([cercul_de_noua()], IESIRE / (n + "3 Cercul de noua, 3, 6 si 9"))
    salveaza([unsprezece()], IESIRE / (n + "4 La 11, doua echipe"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, se imparte sau nu"))
    salveaza(cartonase_porti(), IESIRE / (n + "6 Cartonasele portilor"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
