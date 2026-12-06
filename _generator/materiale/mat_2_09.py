"""Materialele de printat pentru ghidul 2.09 - Vertical și încrucișat.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_09.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.09 - Vertical si incrucisat/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 2" / "2.09 - Vertical si incrucisat" / "Materiale"
PASI = [("1. Vertical în stânga", ROZ), ("2. În cruce", PORTOCALIU), ("3. Vertical în dreapta", TURCOAZ)]


def sageata(d, a, b, culoare, grosime=14, varf=50):
    """Săgeată orizontală de la a la b (b la dreapta lui a)."""
    linie(d, a, (b[0] - varf, b[1]), culoare, grosime)
    d.polygon([((b[0] - varf) * S, (b[1] - varf * 0.7) * S), (b[0] * S, b[1] * S),
               ((b[0] - varf) * S, (b[1] + varf * 0.7) * S)], fill=culoare)


def schema(d, cx, y_sus, sus, jos, pas, px=170):
    """Cele două numere unul sub altul, cu liniile pasului (0 stânga, 1 cruce, 2 dreapta)."""
    col = PASI[pas][1]
    dx, dy = 140, 380
    xs = (cx - dx, cx + dx)
    active = {0: [(0, 0)], 1: [(0, 1), (1, 0)], 2: [(1, 1)]}[pas]
    folosite = {i for i, _ in active} | {j for _, j in active}
    for i in range(2):
        text(d, (xs[i], y_sus), sus[i], px, col if i in folosite else GRI, bold=True)
        text(d, (xs[i], y_sus + dy), jos[i], px, col if i in folosite else GRI, bold=True)
    for i, j in active:
        a = (xs[i], y_sus + 110)
        b = (xs[j], y_sus + dy - 110)
        if i != j:  # în cruce: liniile pleacă de lângă cifre, ca să nu le acopere
            a = (xs[i] + (40 if j > i else -40), y_sus + 100)
            b = (xs[j] + (-40 if j > i else 40), y_sus + dy - 100)
        linie(d, a, b, col, 18)


def cadru_pas(d, cx, pas, sus, jos, randuri, minte):
    titlu, col = PASI[pas]
    dreptunghi(d, (cx - 480, 470), (cx + 480, 2060), col, None, 8, 40)
    text(d, (cx, 570), titlu, 70, col, bold=True)
    schema(d, cx, 820, sus, jos, pas)
    y = 1420
    for t, px in randuri:
        text(d, (cx, y), t, px, MOV, bold=True)
        y += int(px * 1.5)
    if minte is not None:
        text(d, (cx, 1760), "în minte:", 54, GRI)
        text(d, (cx, 1900), minte, 120, col, bold=True)


def pe_pasi_21_13():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Vertical și încrucișat: 21 × 13", 116, MOV, bold=True)
    text(d, (1754, 300), "Trei pași, de la stânga la dreapta", 62, GRI)
    sageata(d, (2290, 300), (2620, 300), GRI, 12, 40)
    for k, (cx, randuri) in enumerate([
        (640, [("2 × 1 = 2", 84)]),
        (1754, [("2 × 3 + 1 × 1 = 7", 76)]),
        (2868, [("1 × 3 = 3", 84)]),
    ]):
        cadru_pas(d, cx, k, "21", "13", randuri, None)
        text(d, (cx, 1850), ["2", "7", "3"][k], 200, PASI[k][1], bold=True)
    text(d, (1754, 2230), "Bucățile 2, 7 și 3 se lipesc: 21 × 13 = 273", 84, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def numarul_creste():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "23 × 14: numărul din minte crește", 116, MOV, bold=True)
    text(d, (1754, 300), "La fiecare pas: ce am, ori 10, plus bucata nouă", 62, GRI)
    for k, (cx, randuri, minte) in enumerate([
        (640, [("2 × 1 = 2", 80)], "2"),
        (1754, [("2 × 4 + 3 × 1 = 11", 72), ("2 × 10 + 11 = 31", 72)], "31"),
        (2868, [("3 × 4 = 12", 80), ("31 × 10 + 12 = 322", 72)], "322"),
    ]):
        cadru_pas(d, cx, k, "23", "14", randuri, minte)
    for x in (1135, 2249):
        sageata(d, (x, 1900), (x + 124, 1900), MOV, 12, 40)
    text(d, (1754, 2230), "23 × 14 = 322", 110, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


FISA = [("21", "13", ("2", "27", "273")), ("12", "13", None), ("31", "22", None), ("24", "13", None),
        ("35", "12", None), ("26", "34", None), ("47", "36", None)]


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Vertical și încrucișat", 104, MOV, bold=True)
    text(d, (160, 340), "Numele: ______________________", 58, MOV, ancora="lm")
    text(d, (160, 460), "Scrie în căsuțe numărul din minte după fiecare pas.", 52, MOV, ancora="lm")
    text(d, (160, 540), "La fiecare pas: ce am, ori 10, plus bucata nouă.", 52, MOV, ancora="lm")
    etichete = ("stânga", "cruce", "dreapta")
    y0, pas_y = 700, 390
    for r, (sus, jos, model) in enumerate(FISA):
        y = y0 + r * pas_y
        if r == 0:
            text(d, (160, y - 40), "Model:", 44, GRI, bold=True, ancora="lm")
        if r == 1:
            linie(d, (160, y - 60), (2320, y - 60), GRI_DESCHIS, 4)
        # numerele unul sub altul, cifră sub cifră; copilul trage singur liniile
        for i in range(2):
            text(d, (330 + i * 150, y + 50), sus[i], 110, MOV, bold=True)
            text(d, (330 + i * 150, y + 210), jos[i], 110, MOV, bold=True)
        text(d, (190, y + 210), "×", 80, GRI, bold=True)
        for k, et in enumerate(etichete):
            x = 820 + k * 520
            dreptunghi(d, (x, y), (x + 380, y + 200), MOV if model is None else GRI, None, 6, 24)
            text(d, (x + 190, y + 250), et, 40, GRI)
            if model:
                text(d, (x + 190, y + 100), model[k], 96, GRI, bold=True)
            if k < 2:
                sageata(d, (x + 400, y + 100), (x + 500, y + 100), GRI, 8, 30)
    subsol(d, 2480, 3508)
    return img


CARTONASE = [("A", "Aproape de 100", TURCOAZ), ("U", "Unitățile fac zece", PORTOCALIU),
             ("V", "Vertical și încrucișat", ROZ)]


def cartonase_alegere():
    """Șase seturi de câte trei cartonașe: A, U, V. Litera spune metoda și la printul alb-negru."""
    img, d = pagina(A4_PORT)
    lat, inalt, marg, spatiu = 720, 480, 120, 40
    for r in range(6):
        for c, (lit, nume, col) in enumerate(CARTONASE):
            x = marg + c * (lat + spatiu)
            y = 170 + r * (inalt + spatiu)
            dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
            text(d, (x + lat / 2, y + 200), lit, 260, col, bold=True)
            text(d, (x + lat / 2, y + 400), nume, 50, MOV, bold=True)
    text(d, (1240, 3330), "Se decupează pe liniile gri. Fiecare copil primește A, U și V.", 40, GRI)
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "2.09 - "
    salveaza([pe_pasi_21_13()], IESIRE / (n + "1 Vertical si incrucisat pe pasi, 21 ori 13"))
    salveaza([numarul_creste()], IESIRE / (n + "2 Numarul din minte creste, 23 ori 14"))
    salveaza([fisa_copilului()], IESIRE / (n + "3 Fisa copilului, trei pasi"))
    salveaza([cartonase_alegere()], IESIRE / (n + "4 Cartonase pentru jocul Pe care o alegi"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
