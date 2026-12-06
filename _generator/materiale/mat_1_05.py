"""Materialele de printat pentru ghidul 1.05 - Dublarea și înjumătățirea.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_1_05.py``.
Scrie în `Ghiduri de predare/Treapta 1/1.05 - Dublarea si injumatatirea/Materiale/`.
"""
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, ROZ, S, TURCOAZ,
                   abac, cartonase, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 1" / "1.05 - Dublarea si injumatatirea" / "Materiale"


def sageata_oriz(d, a, b, col, grosime=16):
    """Săgeată orizontală de la a la b (b la dreapta lui a)."""
    linie(d, a, (b[0] - 60, b[1]), col, grosime)
    d.polygon([((b[0] - 80) * S, (b[1] - 45) * S), (b[0] * S, b[1] * S), ((b[0] - 80) * S, (b[1] + 45) * S)], fill=col)


def sageata_vert(d, x, y1, y2, col, grosime=14, cap=40):
    """Săgeată verticală de la y1 la y2 (în jos dacă y2 > y1, în sus altfel)."""
    semn = 1 if y2 > y1 else -1
    linie(d, (x, y1), (x, y2 - semn * cap), col, grosime)
    d.polygon([((x - cap) * S, (y2 - semn * cap * 1.6) * S), ((x + cap) * S, (y2 - semn * cap * 1.6) * S), (x * S, y2 * S)], fill=col)


def doua_abacuri(titlu, stanga, dreapta, pas_sus, pas_jos, concluzie, tija=None):
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), titlu, 120, MOV, bold=True)
    x_st, x_dr = 400, 2028
    abac(d, x_st, 420, stanga[0], stanga[1])
    abac(d, x_dr, 420, dreapta[0], dreapta[1], goala=tija)
    lat = 120 + 320 * len(stanga[0])
    a, b = x_st + lat + 60, x_dr - 60
    sageata_oriz(d, (a, 1020), (b, 1020), ROZ)
    text(d, ((a + b) / 2, 920), pas_sus, 96, ROZ, bold=True)
    text(d, ((a + b) / 2, 1130), pas_jos, 48, ROZ)
    text(d, (1754, 2180), concluzie, 72, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def cutie(d, c, t, lat=380, inalt=200, col=MOV, px=110):
    x, y = c
    dreptunghi(d, (x - lat / 2, y - inalt / 2), (x + lat / 2, y + inalt / 2), col, ALB, 8, 40)
    text(d, (x, y), t, px, col, bold=True)


def pe_bucati():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Pe bucăți, de la stânga", 120, MOV, bold=True)
    text(d, (1754, 285), "Același drum: în jos dublez, în sus înjumătățesc", 60, GRI)
    cx, dx = 1754, 300
    ys = (560, 1000, 1440, 1880)
    inalt = 200
    # ramurile
    for semn in (-1, 1):
        linie(d, (cx, ys[0] + inalt / 2), (cx + semn * dx, ys[1] - inalt / 2), GRI, 8)
        linie(d, (cx + semn * dx, ys[1] + inalt / 2), (cx + semn * dx, ys[2] - inalt / 2), GRI, 8)
        linie(d, (cx + semn * dx, ys[2] + inalt / 2), (cx, ys[3] - inalt / 2), GRI, 8)
    cutie(d, (cx, ys[0]), "68", 420)
    cutie(d, (cx - dx, ys[1]), "60", 360)
    cutie(d, (cx + dx, ys[1]), "8", 360)
    cutie(d, (cx - dx, ys[2]), "120", 360)
    cutie(d, (cx + dx, ys[2]), "16", 360)
    cutie(d, (cx, ys[3]), "136", 420)
    # stânga: în jos, dublez
    xs = 1020
    sageata_vert(d, xs, ys[0] - 40, ys[3] + 40, ROZ)
    text(d, (xs, ys[0] - 140), "dublez", 72, ROZ, bold=True)
    for y, t in zip(((ys[0] + ys[1]) / 2, (ys[1] + ys[2]) / 2, (ys[2] + ys[3]) / 2), ("tai în bucăți", "dublez fiecare", "adun")):
        text(d, (xs - 70, y), t, 60, ROZ, ancora="rm")
    # dreapta: în sus, înjumătățesc
    xd = 2488
    sageata_vert(d, xd, ys[3] + 40, ys[0] - 40, TURCOAZ)
    text(d, (xd, ys[3] + 140), "înjumătățesc", 72, TURCOAZ, bold=True)
    for y, t in zip(((ys[2] + ys[3]) / 2, (ys[1] + ys[2]) / 2, (ys[0] + ys[1]) / 2), ("tai în bucăți pare", "înjumătățesc fiecare", "adun")):
        text(d, (xd + 70, y), t, 60, TURCOAZ, ancora="lm")
    text(d, (1754, 2260), "Dublul lui 68 e 136. Jumătatea lui 136 e 68.", 72, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def liftul():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Liftul dublurilor", 120, MOV, bold=True)
    text(d, (1754, 285), "Ridici un deget la fiecare etaj", 60, GRI)
    etaje = (1960, 1540, 1120, 700)  # de jos în sus
    degete = ("1 deget", "2 degete", "3 degete")

    def put(cx, numere, col, sus):
        dreptunghi(d, (cx - 330, 520), (cx + 330, 2130), GRI_DESCHIS, None, 10, 40)
        ordine = etaje if sus else etaje[::-1]
        for y, n in zip(ordine, numere):
            cutie(d, (cx, y), str(n), 440, 250, col if n != numere[0] else MOV, 120)
        for i in range(3):
            y1, y2 = ordine[i], ordine[i + 1]
            if sus:
                sageata_vert(d, cx, y1 - 135, y2 + 135, col, 12, 30)
            else:
                sageata_vert(d, cx, y1 + 135, y2 - 135, col, 12, 30)
        return ordine

    # stânga: 17 × 8, urcă
    cx = 1080
    ordine = put(cx, (17, 34, 68, 136), ROZ, True)
    text(d, (cx, 420), "17 × 8", 96, ROZ, bold=True)
    text(d, (cx - 400, ordine[0]), "pornesc", 56, GRI, ancora="rm")
    for y, op, dg in zip(ordine[1:], ("× 2", "× 4", "× 8"), degete):
        text(d, (cx - 400, y - 40), op, 84, ROZ, bold=True, ancora="rm")
        text(d, (cx - 400, y + 50), dg, 52, ROZ, ancora="rm")
    # dreapta: 184 ÷ 8, coboară
    cx = 2428
    ordine = put(cx, (184, 92, 46, 23), TURCOAZ, False)
    text(d, (cx, 420), "184 ÷ 8", 96, TURCOAZ, bold=True)
    text(d, (cx + 400, ordine[0]), "pornesc", 56, GRI, ancora="lm")
    for y, op, dg in zip(ordine[1:], ("÷ 2", "÷ 4", "÷ 8"), degete):
        text(d, (cx + 400, y - 40), op, 84, TURCOAZ, bold=True, ancora="lm")
        text(d, (cx + 400, y + 50), dg, 52, TURCOAZ, ancora="lm")
    text(d, (1754, 2270), "× 4: dublez de două ori. × 8: dublez de trei ori.", 64, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def rand(d, x, y, bucati, px=64):
    """Un rând de fișă: textele se scriu, None devine o linie goală de completat."""
    f = font(px)
    for b in bucati:
        if b is None:
            linie(d, (x + 10, y + 34), (x + 190, y + 34), MOV, 4)
            x += 200
        else:
            text(d, (x, y), b, px, MOV, ancora="lm")
            x += f.getlength(b) / S
    return x


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Dublez și înjumătățesc", 100, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 60, MOV, ancora="lm")

    text(d, (160, 460), "1. Dublează pe bucăți.", 60, MOV, bold=True, ancora="lm")
    for i, n in enumerate((37, 58, 76, 89)):
        rand(d, 220, 580 + i * 125, [f"Dublul lui {n} = ", None, " + ", None, " = ", None])

    text(d, (160, 1150), "2. Aici fiecare cifră se dublează pe locul ei.", 60, MOV, bold=True, ancora="lm")
    for i, n in enumerate((243, 314, 421)):
        rand(d, 220 + i * 730, 1270, [f"{n} × 2 = ", None])

    text(d, (160, 1420), "3. Înjumătățește pe bucăți pare.", 60, MOV, bold=True, ancora="lm")
    for i, n in enumerate((136, 94, 158, 172)):
        rand(d, 220, 1540 + i * 125, [f"Jumătatea lui {n} = ", None, " + ", None, " = ", None])

    text(d, (160, 2110), "4. Liftul: ridică un deget la fiecare etaj.", 60, MOV, bold=True, ancora="lm")
    for i, (a, op, b, pasi) in enumerate(((23, "×", 4, 2), (15, "×", 8, 3), (88, "÷", 4, 2), (216, "÷", 8, 3))):
        rand(d, 220, 2230 + i * 125, [f"{a} {op} {b}:   {a} → ", None] + [" → ", None] * (pasi - 1))

    text(d, (160, 2800), "5. Iese exact? Încercuiește da sau nu.", 60, MOV, bold=True, ancora="lm")
    text(d, (220, 2890), "Dacă dai de un număr impar, te oprești.", 52, GRI, ancora="lm")
    for i, (a, b, pasi) in enumerate(((74, 4, 2), (104, 8, 3), (92, 8, 3))):
        y = 3000 + i * 125
        rand(d, 220, y, [f"{a} ÷ {b}:   {a} → ", None] + [" → ", None] * (pasi - 1))
        text(d, (1900, y), "da", 60, MOV, ancora="mm")
        text(d, (2150, y), "nu", 60, MOV, ancora="mm")
    subsol(d, 2480, 3508)
    return img


# Perechile pentru jocul „Numărul și dublul lui”: niciun număr nu e dublul sau jumătatea altuia decât a perechii lui.
PERECHI_1 = [12, 13, 16, 17, 19, 23, 27, 29, 36, 47]
PERECHI_2 = [45, 57, 67, 69, 73, 78, 85, 89, 95, 125]


def verifica_perechile():
    toate = [x for a in PERECHI_1 + PERECHI_2 for x in (a, 2 * a)]
    assert len(set(toate)) == len(toate), "un număr apare de două ori"
    perechi = {(a, 2 * a) for a in PERECHI_1 + PERECHI_2}
    for x in toate:
        for y in toate:
            if y == 2 * x:
                assert (x, y) in perechi, f"{y} e dublul lui {x}, dar nu sunt pereche"


def cartonasele():
    verifica_perechile()
    rnd = random.Random(105)
    pagini = []
    for lista, col in ((PERECHI_1, MOV), (PERECHI_2, ROZ)):
        numere = [x for a in lista for x in (a, 2 * a)]
        rnd.shuffle(numere)
        pagini += cartonase(numere, 200, col)
    return pagini


if __name__ == "__main__":
    n = "1.05 - "
    salveaza([doua_abacuri("Pe abac: 342 + 342 = 684", ((3, 4, 2), "342"), ((6, 8, 4), "684"),
                           "+ 342", "pe fiecare tijă",
                           "Fiecare cifră s-a dublat pe tija ei: 3 → 6, 4 → 8, 2 → 4.")],
             IESIRE / (n + "1 Pe abac, 342 plus 342"))
    salveaza([doua_abacuri("Pe abac: 68 + 68 = 136", ((0, 6, 8), "68"), ((1, 3, 6), "136"),
                           "+ 68", "adun 60, apoi 8",
                           "Dublul lui 6 e 12: nu încape pe o tijă. Sutele primesc o bilă.", tija=0)],
             IESIRE / (n + "2 Pe abac, 68 plus 68"))
    salveaza([pe_bucati()], IESIRE / (n + "3 Pe bucati, de la stanga"))
    salveaza([liftul()], IESIRE / (n + "4 Liftul dublurilor"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, dublez si injumatatesc"))
    salveaza(cartonasele(), IESIRE / (n + "6 Cartonase pentru jocul Numarul si dublul lui"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
