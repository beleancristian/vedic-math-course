"""Materialele de printat pentru ghidul 1.06 - Suma cifrelor și cercul celor nouă puncte.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_1_06.py``.
Scrie în `Ghiduri de predare/Treapta 1/1.06 - Suma cifrelor si cercul celor noua puncte/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   abac, cartonase, cerc, dreptunghi, linie, pagina, punct_pe_cerc, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 1"
          / "1.06 - Suma cifrelor si cercul celor noua puncte" / "Materiale")
PERECHI = {1: ROZ, 2: PORTOCALIU, 3: TURCOAZ, 4: VERDE}  # perechile lui 9

# Numerele de pe cartonașele jocului „Raza mea”: câte cel puțin două pe fiecare rază.
USOR = [19, 55, 64, 47, 101, 21, 111, 13, 58, 23, 230, 42, 105, 16, 205, 35, 314, 27, 90, 126]
GREU = [181, 1729, 4718, 2873, 7212, 4935, 1903, 6232, 293, 2345, 8889, 1545, 4444, 8125, 3905, 6452,
        3456, 1818, 999, 6030]


def suma_cifrelor(n):
    """Suma cifrelor redusă la o cifră, cu 9 în loc de 0."""
    while n > 9:
        n = sum(int(c) for c in str(n))
    return n


def culoare(k):
    k = k % 9
    if k == 0:
        return MOV
    return PERECHI[min(k, 9 - k)]


def cercul_celor_noua():
    img, d = pagina(A4_LAT)
    text(d, (1754, 190), "Cercul celor nouă puncte", 120, MOV, bold=True)
    text(d, (1754, 330), "Perechile care fac 9 stau față în față", 64, GRI)
    c, r = (1300, 1380), 760
    cerc(d, c, r, GRI_DESCHIS, grosime=10)
    for k, col in PERECHI.items():
        linie(d, punct_pe_cerc(c, r, k, 9), punct_pe_cerc(c, r, 9 - k, 9), col, 16)
    for k in range(1, 10):
        p = punct_pe_cerc(c, r, k, 9)
        cerc(d, p, 62, culoare(k), culoare(k), 4)
        e = punct_pe_cerc(c, r + 150, k, 9)
        text(d, e, str(k), 100, culoare(k), bold=True)
    x, y = 2420, 700
    for k in (1, 2, 3, 4):
        text(d, (x, y), f"{k} + {9 - k} = 9", 96, PERECHI[k], bold=True, ancora="lm")
        y += 180
    text(d, (x, y), "9 stă singur, sus", 96, MOV, bold=True, ancora="lm")
    y += 200
    text(d, (x, y), "Atenție: perechile lui 9,", 60, GRI, ancora="lm")
    text(d, (x, y + 90), "nu ale lui 10.", 60, GRI, ancora="lm")
    text(d, (x, y + 180), "1 merge cu 8, nu cu 9.", 60, GRI, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def cercul_care_creste():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Cercul care crește", 120, MOV, bold=True)
    text(d, (1754, 300), "Pe aceeași rază stau numerele cu aceeași sumă a cifrelor", 60, GRI)
    c = (1250, 1360)
    raze = (240, 415, 590, 765, 940)
    for k in range(9):
        col = MOV if k == 0 else TURCOAZ if k == 5 else GRI_DESCHIS
        linie(d, c, punct_pe_cerc(c, 1000, k, 9), col, 12 if k in (0, 5) else 6)
    for rr in raze:
        cerc(d, c, rr, GRI_DESCHIS, grosime=4)
    cerc(d, c, 18, MOV, MOV)
    for n in range(1, 46):
        rr = raze[(n - 1) // 9]
        p = punct_pe_cerc(c, rr, n, 9)
        if n % 9 == 0:
            cerc(d, p, 58, MOV, MOV, 4)
            text(d, p, str(n), 56, ALB, bold=True)
        elif n % 9 == 5:
            cerc(d, p, 58, TURCOAZ, TURCOAZ, 4)
            text(d, p, str(n), 56, ALB, bold=True)
        else:
            cerc(d, p, 58, ALB, ALB, 1)
            text(d, p, str(n), 56, MOV, bold=True)
    x = 2330
    randuri = [
        ("Raza lui 5:", TURCOAZ, 72, True),
        ("5, 14, 23, 32, 41", TURCOAZ, 72, True),
        ("", MOV, 30, False),
        ("23 + 9 = 32", TURCOAZ, 96, True),
        ("32 + 9 = 41", TURCOAZ, 96, True),
        ("Adaugi 9: un pas mai departe,", GRI, 56, False),
        ("pe aceeași rază.", GRI, 56, False),
        ("", MOV, 30, False),
        ("Sus stau 9, 18, 27, 36, 45.", MOV, 60, True),
        ("Toate au suma cifrelor 9.", MOV, 60, False),
    ]
    y = 640
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.6)
    subsol(d, 3508, 2480)
    return img


def sageata(d, x1, x2, y, eticheta):
    linie(d, (x1, y), (x2 - 60, y), ROZ, 16)
    d.polygon([((x2 - 80) * S, (y - 50) * S), (x2 * S, y * S), ((x2 - 80) * S, (y + 50) * S)], fill=ROZ)
    text(d, ((x1 + x2) / 2, y - 100), eticheta, 100, ROZ, bold=True)


def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Pe abac: adaug 9, suma cifrelor rămâne 5", 104, MOV, bold=True)
    y0 = 380
    xs = (230, 1374, 2518)
    for x0, (z, u) in zip(xs, ((2, 3), (3, 2), (4, 1))):
        abac(d, x0, y0, (z, u), f"{z}{u}")
        text(d, (x0 + 380, y0 + 1200 + 350), f"{z} + {u} = 5", 76, ROZ, bold=True)
    for a, b in zip(xs, xs[1:]):
        sageata(d, a + 760 + 40, b - 40, y0 + 600, "+ 9")
    text(d, (1754, 2170), "La +9 scoți o bilă de pe unități și pui una pe zeci:", 64, MOV)
    text(d, (1754, 2270), "una iese, una intră, suma nu se schimbă.", 64, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Cercul meu de nouă", 110, MOV, bold=True)
    text(d, (160, 340), "Numele: ______________________", 60, MOV, ancora="lm")
    instructiuni = [
        "1. Scrie în jurul cercului numerele de la 1 la 8, după 9.",
        "2. Unește cu aceeași culoare perechile care fac 9.",
        "3. Scrie 10 lângă 1, 11 lângă 2 și tot așa, până la 18.",
    ]
    for i, t in enumerate(instructiuni):
        text(d, (160, 460 + i * 85), t, 52, MOV, ancora="lm")
    c, r = (1240, 1420), 470
    cerc(d, c, r, GRI_DESCHIS, grosime=6)
    for k in range(9):
        cerc(d, punct_pe_cerc(c, r, k, 9), 30, MOV, MOV, 2)
    text(d, punct_pe_cerc(c, r + 95, 9, 9), "9", 72, MOV, bold=True)
    text(d, (160, 2290), "4. Taie cu creionul cifrele care fac 9. Adună ce a rămas.", 52, MOV, ancora="lm")
    for i, n in enumerate((4718, 3456, 2873, 521832)):
        x = 260 if i % 2 == 0 else 1380
        y = 2560 + (i // 2) * 380
        text(d, (x, y), str(n), 130, MOV, bold=True, ancora="lm")
        text(d, (x + 90 + 80 * len(str(n)), y + 20), "→  ____", 90, GRI, ancora="lm")
    subsol(d, 2480, 3508)
    return img


def cifre_mari():
    """Cele nouă cartonașe mari pentru podea: câte patru pe pagină."""
    pagini = []
    lat, inalt = 1040, 1500
    for start in range(1, 10, 4):
        img, d = pagina(A4_PORT)
        for i, k in enumerate(range(start, min(start + 4, 10))):
            x = 150 + (i % 2) * (lat + 100)
            y = 150 + (i // 2) * (inalt + 100)
            dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 50)
            col = MOV if k == 9 else culoare(k)
            text(d, (x + lat / 2, y + inalt / 2 - 80), str(k), 900, col, bold=True)
            # linia de sub cifră arată unde e josul: 6 și 9 nu se mai încurcă
            linie(d, (x + lat * 0.3, y + inalt / 2 + 300), (x + lat * 0.7, y + inalt / 2 + 300), col, 30)
        text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
        pagini.append(img)
    return pagini


def cheia():
    img, d = pagina(A4_PORT)
    text(d, (1240, 200), "Pentru profesor: raza fiecărui cartonaș", 84, MOV, bold=True)
    text(d, (1240, 310), "Raza = suma cifrelor, redusă la o cifră", 52, GRI)
    y = 480
    for k in range(1, 10):
        u = ", ".join(str(n) for n in USOR if suma_cifrelor(n) == k)
        g = ", ".join(str(n) for n in GREU if suma_cifrelor(n) == k)
        text(d, (160, y), f"Raza {k}", 64, MOV, bold=True, ancora="lm")
        text(d, (560, y), u, 56, MOV, ancora="lm")
        text(d, (1400, y), g, 56, ROZ, ancora="lm")
        y += 150
    text(d, (560, 400), "Ușor", 48, GRI, ancora="lm")
    text(d, (1400, 400), "Greu", 48, GRI, ancora="lm")
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "1.06 - "
    salveaza([cercul_celor_noua()], IESIRE / (n + "1 Cercul celor noua puncte"))
    salveaza([cercul_care_creste()], IESIRE / (n + "2 Cercul care creste"))
    salveaza([pe_abac()], IESIRE / (n + "3 Pe abac, 23 plus 9"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, cercul meu de noua"))
    salveaza(cifre_mari() + cartonase(USOR, 200, MOV) + cartonase(GREU, 150, ROZ) + [cheia()],
             IESIRE / (n + "5 Cartonase pentru jocul Raza mea"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
