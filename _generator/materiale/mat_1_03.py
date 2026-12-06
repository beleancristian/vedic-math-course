"""Materialele de printat pentru ghidul 1.03 - Prin adunare și prin scădere.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_1_03.py``.
Scrie în `Ghiduri de predare/Treapta 1/1.03 - Prin adunare si prin scadere/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ,
                   abac, cerc, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 1" / "1.03 - Prin adunare si prin scadere" / "Materiale"


def sageata(d, a, b, col, grosime=16):
    """Săgeată orizontală de la a la b (b la dreapta lui a)."""
    linie(d, a, (b[0] - 60, b[1]), col, grosime)
    d.polygon([((b[0] - 80) * S, (b[1] - 45) * S), (b[0] * S, b[1] * S), ((b[0] - 80) * S, (b[1] + 45) * S)], fill=col)


def trei_abacuri(titlu, stari, pasi, concluzie):
    """stari: trei (cifre, eticheta, tija încadrată); pasi: două (sus, jos) pentru săgeți."""
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), titlu, 120, MOV, bold=True)
    xs = (214, 1374, 2534)
    for x0, (cifre, et, tija) in zip(xs, stari):
        abac(d, x0, 400, cifre, et, goala=tija)
    for i, (sus, jos) in enumerate(pasi):
        a, b = xs[i] + 760 + 40, xs[i + 1] - 40
        sageata(d, (a, 1000), (b, 1000), ROZ)
        text(d, ((a + b) / 2, 900), sus, 64, ROZ, bold=True)
        text(d, ((a + b) / 2, 1090), jos, 44, ROZ)
    text(d, (1754, 2130), concluzie, 84, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def arc_sus(d, x1, x2, y, h, col, grosime=14):
    """Arc deasupra liniei numerelor, de la x1 la x2, cu vârful săgeții în x2."""
    st, dr = min(x1, x2), max(x1, x2)
    d.arc([st * S, (y - h) * S, dr * S, (y + h) * S], 180, 360, fill=col, width=int(grosime * S))
    d.polygon([((x2 - 30) * S, (y - 70) * S), ((x2 + 30) * S, (y - 70) * S), (x2 * S, (y - 12) * S)], fill=col)


def linia_numerelor(d, y, start, stop, pornire, zecea, final, et_mare, et_mic, lant, eticheta):
    x0, x1 = 760, 3300
    pas = (x1 - x0) / (stop - start)
    X = lambda n: x0 + (n - start) * pas
    text(d, (400, y - 40), eticheta, 100, MOV, bold=True)
    linie(d, (x0 - 40, y), (x1 + 40, y), MOV, 8)
    for n in range(start, stop + 1):
        rotund = n % 10 == 0
        linie(d, (X(n), y - (30 if rotund else 18)), (X(n), y + (30 if rotund else 18)), MOV, 8 if rotund else 5)
        if n not in (pornire, final):
            text(d, (X(n), y + 80), str(n), 52 if rotund else 44, MOV if rotund else GRI, bold=rotund)
    # săritura mare (zecea întreagă) și pasul mic (corectura)
    arc_sus(d, X(pornire), X(zecea), y, 420, TURCOAZ)
    text(d, ((X(pornire) + X(zecea)) / 2, y - 480), et_mare, 76, TURCOAZ, bold=True)
    arc_sus(d, X(zecea), X(final), y, 110, ROZ)
    text(d, ((X(zecea) + X(final)) / 2, y - 160), et_mic, 70, ROZ, bold=True)
    cerc(d, (X(pornire), y), 22, MOV, MOV)
    cerc(d, (X(final), y), 26, ROZ, ROZ)
    text(d, (X(pornire), y + 85), str(pornire), 60, MOV, bold=True)
    text(d, (X(final), y + 85), str(final), 60, ROZ, bold=True)
    text(d, (2030, y + 210), lant, 84, MOV, bold=True)


def saritura_mare():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Săritura mare și pasul mic", 120, MOV, bold=True)
    text(d, (1754, 280), "Sari o zece întreagă, apoi îndrepți cu un pas mic", 60, GRI)
    linia_numerelor(d, 900, 35, 50, 38, 48, 45, "+ 10", "− 3", "38 + 10 − 3 = 45", "38 + 7")
    linia_numerelor(d, 1740, 50, 65, 62, 52, 54, "− 10", "+ 2", "62 − 10 + 2 = 54", "62 − 8")
    dreptunghi(d, (500, 2060), (3008, 2350), GRI_DESCHIS, GRI_DESCHIS, 4, 40)
    text(d, (1754, 2140), "La plus am pus prea mult, deci scot.", 70, MOV, bold=True)
    text(d, (1754, 2270), "La minus am luat prea mult, deci pun înapoi.", 70, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def rand(d, x, y, bucati, px=72):
    """Un rând de fișă: textele se scriu, None devine o linie goală de completat."""
    f = font(px)
    for b in bucati:
        if b is None:
            linie(d, (x + 10, y + 34), (x + 190, y + 34), MOV, 4)
            x += 200
        else:
            text(d, (x, y), b, px, MOV, ancora="lm")
            x += f.getlength(b) / S


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Săritura mare și pasul mic", 100, MOV, bold=True)
    text(d, (160, 340), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 500), "1. Pune zecea întreagă, apoi îndreaptă.", 60, MOV, bold=True, ancora="lm")
    for i, (a, op, b, semn) in enumerate([(47, "+", 8, "−"), (26, "+", 9, "−"), (54, "−", 7, "+"), (82, "−", 9, "+")]):
        rand(d, 220, 640 + i * 150, [f"{a} {op} {b} = {a} {op} 10 {semn} ", None, " = ", None])
    text(d, (160, 1260), "2. Scrie tot drumul.", 60, MOV, bold=True, ancora="lm")
    for i, (a, op, b, semn) in enumerate([(65, "+", 8, "−"), (43, "−", 8, "+"), (157, "+", 29, "−"),
                                          (324, "−", 48, "+"), (238, "+", 99, "−"), (605, "−", 97, "+")]):
        rand(d, 220, 1400 + i * 150, [f"{a} {op} {b} = {a} {op} ", None, f" {semn} ", None, " = ", None])
    text(d, (160, 2330), "3. Rotunjești sau mergi direct? Încercuiește, apoi calculează.", 60, MOV, bold=True, ancora="lm")
    for i, (a, op, b) in enumerate([(46, "+", 32), (58, "+", 19), (73, "−", 21), (91, "−", 39)]):
        y = 2470 + i * 150
        rand(d, 220, y, [f"{a} {op} {b} = ", None])
        text(d, (1500, y), "rotunjesc", 60, MOV, ancora="mm")
        text(d, (1950, y), "direct", 60, MOV, ancora="mm")
    subsol(d, 2480, 3508)
    return img


PRETURI = [("creion", 7), ("radieră", 8), ("ascuțitoare", 9), ("caiet", 18), ("pix", 19),
           ("lipici", 27), ("acuarele", 28), ("carioci", 29), ("carte", 38), ("minge", 39),
           ("puzzle", 47), ("penar", 48), ("mașinuță", 49), ("păpușă", 58), ("joc de masă", 59),
           ("rucsac", 68), ("căști", 79), ("ghiozdan", 88), ("trotinetă", 98), ("ceas", 99)]


def magazinul():
    pagini = []
    # pagina 1: etichetele de preț
    img, d = pagina(A4_PORT)
    lat, inalt, marg, spatiu = 530, 610, 120, 40
    for i, (obiect, pret) in enumerate(PRETURI):
        x = marg + (i % 4) * (lat + spatiu)
        y = 180 + (i // 4) * (inalt + spatiu)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        cerc(d, (x + lat / 2, y + 70), 22, GRI, None, 4)
        text(d, (x + lat / 2, y + 190), obiect, 56, MOV)
        text(d, (x + lat / 2, y + 360), str(pret), 170, ROZ, bold=True)
        text(d, (x + lat / 2, y + 510), "lei", 64, ROZ, bold=True)
    text(d, (1240, 3440), "Etichetele de preț. Se decupează pe liniile gri.", 40, GRI)
    pagini.append(img)
    # pagina 2: bancnotele de 10 lei
    img, d = pagina(A4_PORT)
    lat, inalt, sp = 700, 440, 40
    for i in range(18):
        x = 150 + (i % 3) * (lat + sp)
        y = 200 + (i // 3) * (inalt + sp)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 20)
        dreptunghi(d, (x + 30, y + 30), (x + lat - 30, y + inalt - 30), TURCOAZ, None, 6, 20)
        text(d, (x + lat / 2, y + inalt / 2 - 20), "10 lei", 130, TURCOAZ, bold=True)
        text(d, (x + lat / 2, y + inalt - 85), "de jucărie", 36, GRI)
        text(d, (x + 80, y + 80), "10", 44, TURCOAZ, bold=True)
        text(d, (x + lat - 80, y + inalt - 80), "10", 44, TURCOAZ, bold=True)
    text(d, (1240, 3440), "Bancnotele de 10 lei. Se decupează pe liniile gri.", 40, GRI)
    pagini.append(img)
    # pagina 3: monedele de 1 leu
    img, d = pagina(A4_PORT)
    r = 200
    for i in range(35):
        x = 300 + (i % 5) * 470
        y = 330 + (i // 5) * 450
        cerc(d, (x, y), r, GRI, None, 4)
        cerc(d, (x, y), r - 30, PORTOCALIU, None, 6)
        text(d, (x, y - 25), "1", 130, PORTOCALIU, bold=True)
        text(d, (x, y + 85), "leu", 52, PORTOCALIU, bold=True)
    text(d, (1240, 3440), "Monedele de 1 leu. Se decupează pe liniile gri.", 40, GRI)
    pagini.append(img)
    return pagini




if __name__ == "__main__":
    n = "1.03 - "
    salveaza([trei_abacuri("Pe abac: 38 + 7 = 45",
                           [((3, 8), "38", None), ((3, 5), "35", 1), ((4, 5), "45", 0)],
                           [("scot 3", "de pe unități"), ("pun o zece", "pe zeci")],
                           "Plus 7 pe abac: scot 3, pun o zece.")],
             IESIRE / (n + "1 Pe abac, 38 plus 7"))
    salveaza([trei_abacuri("Pe abac: 62 − 8 = 54",
                           [((6, 2), "62", None), ((5, 2), "52", 0), ((5, 4), "54", 1)],
                           [("scot o zece", "de pe zeci"), ("pun 2", "pe unități")],
                           "Minus 8 pe abac: scot o zece, pun 2.")],
             IESIRE / (n + "2 Pe abac, 62 minus 8"))
    salveaza([saritura_mare()], IESIRE / (n + "3 Saritura mare si pasul mic"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, saritura mare si pasul mic"))
    salveaza(magazinul(), IESIRE / (n + "5 Magazinul fara maruntis"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
