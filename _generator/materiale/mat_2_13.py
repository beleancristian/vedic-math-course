"""Materialele de printat pentru ghidul 2.13 - Stelele tablelor (șabloanele tablelor pe cercul celor nouă puncte și pătratul vedic).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_13.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.13 - Stelele tablelor/Materiale/`.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   cerc, dreptunghi, linie, pagina, punct_pe_cerc, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 2"
          / "2.13 - Stelele tablelor" / "Materiale")
PERECHI = {1: ROZ, 2: PORTOCALIU, 3: TURCOAZ, 4: VERDE}  # tablele care fac 9 împreună au aceeași culoare


def cifra(n):
    """Suma cifrelor redusă la o cifră, cu 9 în loc de 0."""
    return 9 if n % 9 == 0 else n % 9


def culoare(k):
    k = k % 9
    if k == 0:
        return MOV
    return PERECHI[min(k, 9 - k)]


def sirul(k):
    return [cifra(k * n) for n in range(1, 10)]


def sageata_pe_linie(d, a, b, col, marime=38, unde=0.55, max_dist=None):
    """Un vârf de săgeată pe segmentul a-b, ca să se vadă sensul în care merge linia.

    max_dist: pe liniile lungi, săgeata stă cel mult atât de departe de început (nu se pierde în mijlocul stelei).
    """
    if max_dist:
        unde = min(unde, max_dist / max(1.0, math.dist(a, b)))
    x = a[0] + (b[0] - a[0]) * unde
    y = a[1] + (b[1] - a[1]) * unde
    u = math.atan2(b[1] - a[1], b[0] - a[0])
    varf = (x + marime * math.cos(u), y + marime * math.sin(u))
    st = (x + marime * math.cos(u + 2.5), y + marime * math.sin(u + 2.5))
    dr = (x + marime * math.cos(u - 2.5), y + marime * math.sin(u - 2.5))
    d.polygon([(p[0] * S, p[1] * S) for p in (varf, st, dr)], fill=col)


def steaua(d, c, r, k, col, grosime=10, cifre_px=44, sageti=False, sageata_px=34):
    """Tabla lui k pe cercul celor nouă puncte: linii în ordinea sumelor de cifre, înapoi la primul punct."""
    cerc(d, c, r, GRI_DESCHIS, grosime=4)
    s = sirul(k)
    drum = s + [s[0]]
    if k % 9:
        for i, (a, b) in enumerate(zip(drum, drum[1:])):
            if a == b:
                continue
            pa, pb = punct_pe_cerc(c, r, a, 9), punct_pe_cerc(c, r, b, 9)
            linie(d, pa, pb, col, grosime)
            if sageti:
                sageata_pe_linie(d, pa, pb, col, sageata_px)
            elif i == 0:
                sageata_pe_linie(d, pa, pb, col, sageata_px, max_dist=r * 0.55)
    for p in range(1, 10):
        cerc(d, punct_pe_cerc(c, r, p, 9), 12, GRI, GRI, 2)
        text(d, punct_pe_cerc(c, r + cifre_px * 1.25, p, 9), str(p), cifre_px, MOV, bold=True)
    # punctul de plecare, mai mare
    cerc(d, punct_pe_cerc(c, r, s[0], 9), 26, col, col, 2)


def stelele_tablelor():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Stelele tablelor", 120, MOV, bold=True)
    text(d, (1754, 290), "Tablele care fac 9 împreună au același desen, parcurs invers", 60, GRI)
    xs = (351, 1052, 1754, 2456, 3157)
    r = 225
    for rand, (cy, table) in enumerate(((820, (1, 2, 4, 3, 9)), (1720, (8, 7, 5, 6)))):
        for x, k in zip(xs, table):
            col = culoare(k)
            text(d, (x, cy - r - 130), f"Tabla lui {k}", 60, col, bold=True)
            steaua(d, (x, cy), r, k, col, grosime=9, cifre_px=42, sageata_px=40)
            text(d, (x, cy + r + 120), ", ".join(str(v) for v in sirul(k)), 40, col, bold=True)
    x = 3157
    randuri = [("1 și 8", ROZ), ("2 și 7", PORTOCALIU), ("4 și 5", VERDE), ("3 și 6", TURCOAZ)]
    text(d, (x, 1440), "Perechile:", 54, MOV, bold=True)
    for i, (t, col) in enumerate(randuri):
        text(d, (x, 1540 + i * 90), t, 54, col, bold=True)
    text(d, (x, 1540 + 4 * 90 + 20), "9 stă pe loc.", 54, MOV, bold=True)
    text(d, (1754, 2290), "Punctul mare e locul de plecare. Săgeata arată încotro pornește linia.", 50, GRI)
    subsol(d, 3508, 2480)
    return img


def tabla_lui_2():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Tabla lui 2 pe cerc", 120, MOV, bold=True)
    text(d, (1754, 290), "Linia sare mereu peste un punct", 60, GRI)
    c, r = (1150, 1380), 760
    steaua(d, c, r, 2, PORTOCALIU, grosime=14, cifre_px=100, sageti=True, sageata_px=55)
    x1, x2, y = 2280, 3020, 520
    for n in range(1, 11):
        p = 2 * n
        col = ROZ if n == 10 else MOV
        text(d, (x1, y), f"2 × {n} = {p}", 80, col, bold=n == 10, ancora="lm")
        cif = f"{p // 10} + {p % 10} = {cifra(p)}" if p > 9 else str(p)
        text(d, (x2, y), cif, 80, ROZ if n == 10 else PORTOCALIU, bold=True, ancora="lm")
        y += 150
    text(d, (x1, y + 40), "La 2 × 10 linia a ajuns înapoi pe 2", 56, ROZ, bold=True, ancora="lm")
    text(d, (x1, y + 130), "și desenul o ia de la capăt.", 56, ROZ, bold=True, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def grila_patrat(d, x0, y0, cel, colorat, px):
    """Pătratul vedic: capul de tabel (1-9) pe rândul de sus și pe coloana din stânga, apoi sumele de cifre."""
    for i in range(10):
        for j in range(10):
            a = (x0 + j * cel, y0 + i * cel)
            b = (a[0] + cel, a[1] + cel)
            if i == 0 or j == 0:
                d.rectangle([a[0] * S, a[1] * S, b[0] * S, b[1] * S], fill=GRI_DESCHIS, outline=GRI, width=2 * S)
                t = "×" if i == j == 0 else str(max(i, j))
                text(d, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), t, px * 0.85, GRI if i == j == 0 else MOV, bold=True)
            else:
                d.rectangle([a[0] * S, a[1] * S, b[0] * S, b[1] * S], outline=GRI, width=2 * S)
                v = cifra(i * j)
                text(d, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), str(v), px, culoare(v) if colorat else MOV,
                     bold=colorat)
    # conturul gros din jur
    d.rectangle([x0 * S, y0 * S, (x0 + 10 * cel) * S, (y0 + 10 * cel) * S], outline=MOV, width=6 * S)


def patratul_vedic():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Pătratul vedic", 110, MOV, bold=True)
    text(d, (1754, 270), "Tabla înmulțirii, cu fiecare rezultat înlocuit de suma cifrelor lui", 56, GRI)
    grila_patrat(d, 230, 360, 188, True, 80)
    x, y = 2230, 520
    text(d, (x, y), "Ce se vede în pătrat:", 64, MOV, bold=True, ancora="lm")
    puncte = [
        ("Ultimul rând și ultima coloană:", "numai 9."),
        ("Rândul 4 e la fel cu coloana 4.", "La fel la toate rândurile."),
        ("Rândul 2 și rândul 7 fac 9", "în fiecare căsuță (sau 9 și 9)."),
        ("Rândurile 3 și 6 au doar", "3, 6 și 9."),
        ("Diagonala, 1 × 1 până la 9 × 9:", "1, 4, 9, 7, 7, 9, 4, 1, 9."),
    ]
    y += 150
    for a, b in puncte:
        cerc(d, (x + 18, y), 14, ROZ, ROZ, 2)
        text(d, (x + 60, y), a, 52, MOV, ancora="lm")
        text(d, (x + 60, y + 75), b, 52, MOV, ancora="lm")
        y += 250
    subsol(d, 3508, 2480)
    return img


def fisa_cercuri():
    """Foaia cu cercuri goale: pagina 1, șase cercuri cu căsuțele pentru sume; pagina 2, nouă cercuri."""
    pagini = []
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Stelele tablelor", 110, MOV, bold=True)
    text(d, (160, 330), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 440), "1. Scrie în căsuțe suma cifrelor de la × 1 până la × 9.", 50, MOV, ancora="lm")
    text(d, (160, 515), "2. Unește punctele în ordinea din căsuțe, apoi înapoi la primul.", 50, MOV, ancora="lm")
    r, lat_c, gol = 270, 96, 12
    for rand in range(3):
        for col in range(2):
            cx = 640 + col * 1200
            yb = 610 + rand * 930
            text(d, (cx, yb + 40), "Tabla lui ______", 58, MOV, bold=True)
            c = (cx, yb + 440)
            cerc(d, c, r, GRI, grosime=5)
            for p in range(1, 10):
                cerc(d, punct_pe_cerc(c, r, p, 9), 17, MOV, MOV, 2)
                text(d, punct_pe_cerc(c, r + 58, p, 9), str(p), 44, MOV, bold=True)
            x0 = cx - (9 * lat_c + 8 * gol) / 2
            y0 = yb + 790
            for i in range(9):
                a = (x0 + i * (lat_c + gol), y0)
                dreptunghi(d, a, (a[0] + lat_c, a[1] + lat_c), GRI, None, 4, 14)
    subsol(d, 2480, 3508)
    pagini.append(img)

    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Toate tablele pe o foaie", 100, MOV, bold=True)
    text(d, (160, 330), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 440), "Desenează tablele de la 1 la 9. Colorează la fel tablele care au același desen.", 44, MOV,
         ancora="lm")
    r = 265
    for rand in range(3):
        for col in range(3):
            cx = 440 + col * 800
            yb = 560 + rand * 940
            text(d, (cx, yb + 40), "Tabla lui ____", 54, MOV, bold=True)
            c = (cx, yb + 470)
            cerc(d, c, r, GRI, grosime=5)
            for p in range(1, 10):
                cerc(d, punct_pe_cerc(c, r, p, 9), 16, MOV, MOV, 2)
                text(d, punct_pe_cerc(c, r + 56, p, 9), str(p), 42, MOV, bold=True)
    subsol(d, 2480, 3508)
    pagini.append(img)
    return pagini


def patrat_de_colorat():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Pătratul vedic de colorat", 100, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 440), "1. Colorează toate căsuțele în care scrie 1.", 52, MOV, ancora="lm")
    text(d, (160, 520), "2. Cu altă culoare, colorează toate căsuțele în care scrie 8.", 52, MOV, ancora="lm")
    grila_patrat(d, 190, 640, 210, False, 96)
    text(d, (160, 2900), "Câte căsuțe cu 1 ai găsit? ______   Câte cu 8? ______", 56, MOV, ancora="lm")
    text(d, (160, 3040), "Ce observi la cele două desene? ____________________________", 56, MOV, ancora="lm")
    text(d, (160, 3160), "__________________________________________________________", 56, MOV, ancora="lm")
    subsol(d, 2480, 3508)
    return img


def drum_pe_patratele(rand=4, parcurgeri=4):
    """Punctele desenului pe pătrățele: înainte cât scrie cifra, apoi un sfert de tură la stânga."""
    directii = [(1, 0), (0, -1), (-1, 0), (0, 1)]  # dreapta, sus, stânga, jos (y crește în jos pe pagină)
    x, y, k = 0, 0, 0
    bucati = []
    for _ in range(parcurgeri):
        pts = [(x, y)]
        for v in sirul(rand):
            dx, dy = directii[k % 4]
            x, y = x + dx * v, y + dy * v
            pts.append((x, y))
            k += 1
        bucati.append(pts)
    return bucati


def desenul_pe_patratele():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Desenul pe pătrățele: rândul 4", 110, MOV, bold=True)
    text(d, (1754, 270), "4, 8, 3, 7, 2, 6, 1, 5, 9, apoi de la capăt", 60, GRI)
    bucati = drum_pe_patratele()
    toate = [p for b in bucati for p in b]
    xmin, xmax = min(p[0] for p in toate), max(p[0] for p in toate)
    ymin, ymax = min(p[1] for p in toate), max(p[1] for p in toate)
    zona = (180, 380, 2080, 2280)  # x0, y0, x1, y1
    pas = min((zona[2] - zona[0]) / (xmax - xmin + 2), (zona[3] - zona[1]) / (ymax - ymin + 2))
    ox = zona[0] + ((zona[2] - zona[0]) - pas * (xmax - xmin)) / 2 - xmin * pas
    oy = zona[1] + ((zona[3] - zona[1]) - pas * (ymax - ymin)) / 2 - ymin * pas

    def P(p):
        return (ox + p[0] * pas, oy + p[1] * pas)

    for gx in range(xmin - 1, xmax + 2):
        linie(d, P((gx, ymin - 1)), P((gx, ymax + 1)), GRI_DESCHIS, 2)
    for gy in range(ymin - 1, ymax + 2):
        linie(d, P((xmin - 1, gy)), P((xmax + 1, gy)), GRI_DESCHIS, 2)
    culori = (ROZ, PORTOCALIU, TURCOAZ, VERDE)
    for b, col in zip(bucati, culori):
        for a, c in zip(b, b[1:]):
            linie(d, P(a), P(c), col, 11)
    cerc(d, P((0, 0)), 26, MOV, MOV, 2)
    sageata_pe_linie(d, P((0, 0)), P((4, 0)), ROZ, 44, 0.6)
    x, y = 2250, 560
    randuri = [
        ("Cum se desenează:", MOV, 64, True),
        ("Pornești din punctul mov, spre dreapta.", MOV, 50, False),
        ("Mergi câte pătrățele scrie cifra,", MOV, 50, False),
        ("apoi te întorci la stânga.", MOV, 50, False),
        ("", MOV, 30, False),
        ("Prima trecere prin rând: roz", ROZ, 50, True),
        ("A doua: portocaliu", PORTOCALIU, 50, True),
        ("A treia: turcoaz", TURCOAZ, 50, True),
        ("A patra: verde", VERDE, 50, True),
        ("", MOV, 30, False),
        ("După patru treceri ajungi", MOV, 50, False),
        ("exact de unde ai plecat.", MOV, 50, True),
    ]
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.75)
    subsol(d, 3508, 2480)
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
            col = culoare(k)
            text(d, (x + lat / 2, y + inalt / 2 - 80), str(k), 900, col, bold=True)
            # linia de sub cifră arată unde e josul: 6 și 9 nu se mai încurcă
            linie(d, (x + lat * 0.3, y + inalt / 2 + 300), (x + lat * 0.7, y + inalt / 2 + 300), col, 30)
        text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
        pagini.append(img)
    return pagini


if __name__ == "__main__":
    n = "2.13 - "
    salveaza([stelele_tablelor()], IESIRE / (n + "1 Stelele tablelor"))
    salveaza([tabla_lui_2()], IESIRE / (n + "2 Tabla lui 2 pe cerc"))
    salveaza([patratul_vedic()], IESIRE / (n + "3 Patratul vedic"))
    salveaza(fisa_cercuri(), IESIRE / (n + "4 Fisa copilului, cercuri goale"))
    salveaza([patrat_de_colorat()], IESIRE / (n + "5 Fisa copilului, patratul de colorat"))
    salveaza([desenul_pe_patratele()], IESIRE / (n + "6 Desenul pe patratele, randul 4"))
    salveaza(cifre_mari(), IESIRE / (n + "7 Cifrele mari pentru jocul Steaua din sfoara"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
