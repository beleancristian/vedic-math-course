"""Materialele de printat pentru ghidul 3.03 - Împărțirea la 9.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_3_03.py``.
Scrie în `Ghiduri de predare/Treapta 3/3.03 - Impartirea la 9/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, ROZ, S, TURCOAZ,
                   cartonase, cerc, dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 3"
          / "3.03 - Impartirea la 9" / "Materiale")


def sageata(d, a, b, culoare, grosime=10, varf=34):
    """Săgeată dreaptă de la a la b, cu vârful în b."""
    import math
    ux, uy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(ux, uy)
    ux, uy = ux / L, uy / L
    baza = (b[0] - ux * varf, b[1] - uy * varf)
    linie(d, a, baza, culoare, grosime)
    px, py = -uy, ux
    pts = [(b[0], b[1]), (baza[0] + px * varf * 0.6, baza[1] + py * varf * 0.6),
           (baza[0] - px * varf * 0.6, baza[1] - py * varf * 0.6)]
    d.polygon([(x * S, y * S) for x, y in pts], fill=culoare)


def asezare(d, x0, y0, cifre, mijloc=None, jos=None, cel=240, px=130, sageti=False,
            casute=False, col_cat=MOV, col_rest=ROZ):
    """Așezarea pe trei rânduri: 9 și 1 în stânga, deîmpărțitul sus, bara înaintea ultimei cifre.

    cifre: cifrele deîmpărțitului (de exemplu [2, 3, 0, 1]).
    mijloc, jos: liste cât `cifre`, cu text sau None (rândul din mijloc și rândul sumelor).
    sageti: săgețile care arată copierea cifrei câtului o coloană mai la dreapta.
    casute: pentru fișa copilului, căsuțe goale pe rândurile de completat.
    Întoarce coordonatele utile (x-ul fiecărei coloane, y-ul fiecărui rând, marginile).
    """
    n = len(cifre)
    mijloc = mijloc or [None] * n
    jos = jos or [None] * n
    xs = [x0 + cel * (i + 1.5) for i in range(n)]
    ys = [y0 + cel * (k + 0.5) for k in range(3)]
    dr = x0 + cel * (n + 1)
    gros = max(6, cel // 26)
    # stânga: divizorul și complementul
    text(d, (x0 + cel / 2, ys[0]), "9", px, MOV, bold=True)
    text(d, (x0 + cel / 2, ys[1]), "1", px, TURCOAZ, bold=True)
    linie(d, (x0 + cel, y0 + 10), (x0 + cel, y0 + 3 * cel - 10), MOV, gros)
    # linia de sub rândul din mijloc
    linie(d, (x0 + cel, y0 + 2 * cel), (dr, y0 + 2 * cel), MOV, gros)
    # bara: ce e dincolo de ea ajunge rest
    xb = x0 + cel * n
    linie(d, (xb, y0 + 10), (xb, y0 + 3 * cel - 10), ROZ, gros * 2)
    if casute:
        for i in range(n):
            for k in (1, 2):
                a = (xs[i] - cel * 0.38, ys[k] - cel * 0.38)
                b = (xs[i] + cel * 0.38, ys[k] + cel * 0.38)
                if k == 1 and i == 0:
                    dreptunghi(d, a, b, GRI_DESCHIS, GRI_DESCHIS, 2, cel * 0.12)
                else:
                    dreptunghi(d, a, b, GRI, None, 3, cel * 0.12)
    for i, c in enumerate(cifre):
        text(d, (xs[i], ys[0]), str(c), px, MOV, bold=True)
        if mijloc[i] is not None:
            text(d, (xs[i], ys[1]), mijloc[i], px * 0.85, TURCOAZ, bold=True)
        if jos[i] is not None:
            col = col_rest if i == n - 1 else col_cat
            text(d, (xs[i], ys[2]), jos[i], px, col, bold=True)
    if sageti:
        for i in range(n - 1):
            if jos[i] is not None and mijloc[i + 1] is not None:
                a = (xs[i] + cel * 0.22, ys[2] - cel * 0.28)
                b = (xs[i + 1] - cel * 0.26, ys[1] + cel * 0.24)
                sageata(d, a, b, TURCOAZ, max(6, cel // 30), cel * 0.14)
    return xs, ys, x0, dr


def asezarea_pe_trei_randuri():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Împărțirea la 9: 2301 ÷ 9", 116, MOV, bold=True)
    text(d, (1754, 300), "Trei rânduri și o bară. Nu împart, doar adun.", 62, GRI)
    xs, ys, x0, dr = asezare(d, 330, 620, [2, 3, 0, 1], [None, "2", "5", "5"], ["2", "5", "5", "6"],
                             cel=290, px=160, sageti=True)
    # etichete
    text(d, ((xs[0] + xs[2]) / 2, 540), "deîmpărțitul", 50, GRI)
    text(d, (xs[3], 540), "după bară", 50, ROZ)
    y_ac = ys[2] + 250
    linie(d, (xs[0] - 110, y_ac - 60), (xs[2] + 110, y_ac - 60), MOV, 8)
    text(d, ((xs[0] + xs[2]) / 2, y_ac + 20), "câtul: 255", 72, MOV, bold=True)
    linie(d, (xs[3] - 90, y_ac - 60), (xs[3] + 90, y_ac - 60), ROZ, 8)
    text(d, (xs[3], y_ac + 20), "restul: 6", 72, ROZ, bold=True)
    text(d, (x0 + 145, ys[2] + 240), "9 cu 1 sub 10", 40, TURCOAZ)
    # pașii, în dreapta
    x = 2020
    randuri = [
        ("1. Prima cifră coboară: 2.", MOV, 66, True),
        ("2. O copiez în coloana următoare", MOV, 66, True),
        ("    și adun: 3 + 2 = 5.", MOV, 66, True),
        ("3. Copiez 5 și adun: 0 + 5 = 5.", MOV, 66, True),
        ("4. După bară: 1 + 5 = 6.", ROZ, 66, True),
        ("", MOV, 50, False),
        ("Câtul 255, restul 6.", MOV, 78, True),
        ("", MOV, 50, False),
        ("Verific: 255 × 9 + 6 = 2301", GRI, 60, False),
    ]
    y = 700
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.75)
    text(d, (1754, 2250), "Săgeata: cifra câtului se copiază o coloană mai la dreapta.", 58, TURCOAZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def bomboana(d, c, col, r=46):
    cerc(d, c, r, col, col, 3)


def bomboanele():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "23 de bomboane, în pungi de câte 9", 110, MOV, bold=True)
    text(d, (1754, 300), "Două pachete de câte 10 și încă 3 bomboane", 62, GRI)
    pas, x_st = 118, 330
    for k, y in enumerate((760, 1200)):
        # pachetul de 10 (gri) și punga de 9 (turcoaz) din el
        dreptunghi(d, (x_st - 100, y - 150), (x_st + 9 * pas + 100, y + 150), GRI, None, 6, 40)
        dreptunghi(d, (x_st - 75, y - 90), (x_st + 8 * pas + 75, y + 90), TURCOAZ, None, 10, 60)
        for j in range(10):
            bomboana(d, (x_st + j * pas, y), MOV if j < 9 else ROZ)
        text(d, (x_st + 4 * pas, y - 205), f"pachetul {k + 1}: o pungă de 9", 50, TURCOAZ, bold=True)
        text(d, (x_st + 9 * pas, y + 205), "+1", 60, ROZ, bold=True)
    y = 1640
    for j in range(3):
        bomboana(d, (x_st + j * pas, y), ROZ)
    text(d, (x_st + 3 * pas + 20, y), "încă 3", 60, ROZ, bold=True, ancora="lm")
    x = 2020
    randuri = [
        ("Din fiecare pachet de 10", MOV, 66, True),
        ("iese o pungă de 9 și rămâne 1.", MOV, 66, True),
        ("", MOV, 40, False),
        ("2 pachete, deci 2 pungi.", MOV, 66, True),
        ("Rămân 1 + 1 + 3 = 5.", ROZ, 66, True),
        ("", MOV, 40, False),
        ("23 ÷ 9 dă 2 rest 5", MOV, 92, True),
    ]
    y = 760
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.75)
    text(d, (1754, 2080), "Câtul: câte pachete, adică prima cifră.", 62, MOV, bold=True)
    text(d, (1754, 2210), "Restul: bomboanele rămase, adică 2 + 3, suma cifrelor.", 62, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def restul_prea_mare():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Restul prea mare", 116, MOV, bold=True)
    text(d, (1754, 300), "Restul trebuie să fie mai mic decât 9", 62, GRI)
    # stânga: 75 ÷ 9
    text(d, (870, 480), "75 ÷ 9", 84, MOV, bold=True)
    xs, ys, x0, dr = asezare(d, 500, 580, [7, 5], [None, "7"], ["7", "12"], cel=250, px=140, sageti=True)
    y = 1460
    for t, col, px in [("12 trece de 9: mai încape un 9.", MOV, 56),
                       ("Câtul: 7 + 1 = 8", MOV, 60),
                       ("Restul: 12 − 9 = 3", ROZ, 60),
                       ("75 ÷ 9 dă 8 rest 3", MOV, 72)]:
        text(d, (875, y), t, px, col, bold=True)
        y += int(px * 1.9)
    # dreapta: 2025 ÷ 9
    text(d, (2620, 480), "2025 ÷ 9", 84, MOV, bold=True)
    xs, ys, x0, dr = asezare(d, 1995, 580, [2, 0, 2, 5], [None, "2", "2", "4"], ["2", "2", "4", "9"],
                             cel=250, px=140, sageti=True)
    y = 1460
    for t, col, px in [("Restul 9: încă un 9 întreg.", MOV, 56),
                       ("Câtul: 224 + 1 = 225", MOV, 60),
                       ("Restul: 9 − 9 = 0", ROZ, 60),
                       ("2025 se împarte exact la 9", MOV, 72)]:
        text(d, (2620, y), t, px, col, bold=True)
        y += int(px * 1.9)
    linie(d, (1754, 470), (1754, 2130), GRI_DESCHIS, 6)
    text(d, (1754, 2260), "Câte un 9 scot din rest, cu atât crește câtul.", 64, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def transportul():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Transportul: 4731 ÷ 9", 116, MOV, bold=True)
    text(d, (1754, 300), "Sumele cu două cifre se scriu întregi", 62, GRI)
    xs, ys, x0, dr = asezare(d, 280, 560, [4, 7, 3, 1], [None, "4", "11", "14"], ["4", "11", "14", "15"],
                             cel=300, px=140, sageti=True)
    text(d, ((xs[0] + xs[2]) / 2, ys[2] + 250), "câtul nestrâns", 52, MOV, bold=True)
    text(d, (xs[3], ys[2] + 250), "restul prea mare", 52, ROZ, bold=True)
    x = 2030
    randuri = [
        ("Strâng câtul:", MOV, 64, True),
        ("ce am, ori 10, plus bucata nouă.", MOV, 64, True),
        ("", MOV, 30, False),
        ("4", MOV, 72, True),
        ("4 × 10 + 11 = 51", MOV, 72, True),
        ("51 × 10 + 14 = 524", MOV, 72, True),
        ("", MOV, 30, False),
        ("Restul 15 trece de 9:", ROZ, 64, True),
        ("câtul 525, restul 15 − 9 = 6.", ROZ, 64, True),
    ]
    y = 640
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.8)
    text(d, (1754, 2240), "Verific: 525 × 9 + 6 = 4731", 66, GRI, bold=True)
    subsol(d, 3508, 2480)
    return img


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Împărțirea la 9", 104, MOV, bold=True)
    text(d, (160, 330), "Numele: ______________________", 58, MOV, ancora="lm")
    text(d, (160, 450), "Completează rândul din mijloc și rândul de jos.", 52, MOV, ancora="lm")
    text(d, (160, 530), "Scrie câtul și restul. Verifică pe abac sau cu înmulțirea.", 52, MOV, ancora="lm")
    numere = [32, 51, 142, 213, 1213, 3102, 75, 2025]
    cel = 150
    for k, nr in enumerate(numere):
        cifre = [int(c) for c in str(nr)]
        col, rand = k % 2, k // 2
        x_casa = 160 + col * 1120
        y0 = 680 + rand * 690
        lat = cel * (len(cifre) + 1)
        x0 = x_casa + (1040 - lat) / 2
        text(d, (x_casa + 20, y0 - 20), f"{k + 1}.", 52, MOV, bold=True, ancora="lm")
        if nr in (75, 2025):
            text(d, (x_casa + 1040, y0 - 20), "pentru mai târziu: restul prea mare", 40, GRI, ancora="rm")
        asezare(d, x0, y0 + 30, cifre, cel=cel, px=92, casute=True)
        text(d, (x_casa + 520, y0 + 30 + 3 * cel + 80), "Câtul: ______   Restul: ______", 48, MOV)
    subsol(d, 2480, 3508)
    return img


def semnul_restului():
    img, d = pagina(A4_LAT)
    dreptunghi(d, (160, 160), (3348, 2320), ROZ, None, 24, 80)
    text(d, (1754, 1100), "REST", 760, ROZ, bold=True)
    text(d, (1754, 1900), "vagonul de după bară", 110, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


if __name__ == "__main__":
    n = "3.03 - "
    salveaza([asezarea_pe_trei_randuri()], IESIRE / (n + "1 Trei randuri si o bara, 2301 impartit la 9"))
    salveaza([bomboanele()], IESIRE / (n + "2 Bomboanele, 23 impartit la 9"))
    salveaza([restul_prea_mare()], IESIRE / (n + "3 Restul prea mare, 75 si 2025"))
    salveaza([transportul()], IESIRE / (n + "4 Transportul, 4731 impartit la 9"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, trei randuri"))
    cifre = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0] * 2
    salveaza(cartonase(cifre, 300, MOV) + [semnul_restului()], IESIRE / (n + "6 Cartonase pentru Trenul sumelor"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
