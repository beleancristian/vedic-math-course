"""Materialele de printat pentru ghidul 2.11 - Spune de la prima cifră (Înmulțirea de la stânga la dreapta).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_11.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.11 - Spune de la prima cifra/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ,
                   dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 2" / "2.11 - Spune de la prima cifra" / "Materiale"


def sageata_sus(d, x, y_jos, y_sus, culoare, grosime=12, varf=40):
    """Săgeată verticală, de jos în sus, cu vârful la y_sus."""
    linie(d, (x, y_jos), (x, y_sus + varf), culoare, grosime)
    d.polygon([((x - varf * 0.7) * S, (y_sus + varf) * S), (x * S, y_sus * S),
               ((x + varf * 0.7) * S, (y_sus + varf) * S)], fill=culoare)


def coloane(d, xs, nume, y_sus, y_jos, lat=180):
    """Benzile gri ale pozițiilor (mii, sute, zeci, unități), cu numele deasupra."""
    for x, n in zip(xs, nume):
        dreptunghi(d, (x - lat / 2, y_sus), (x + lat / 2, y_jos), GRI_DESCHIS, GRI_DESCHIS, 2, 30)
        text(d, (x, y_sus - 60), n, 50, GRI)


def bucata(d, xs, col_unitati, valoare, y, culoare, px):
    """Scrie cifrele bucății pe coloanele lor; ultima cifră stă pe coloana col_unitati."""
    cifre = str(valoare)
    for k, c in enumerate(reversed(cifre)):
        text(d, (xs[col_unitati - k], y), c, px, culoare, bold=True)


def casute_rezultat(d, xs, y, cifre, px, lat=170, inalt=210):
    for x, c in zip(xs[len(xs) - len(cifre):], cifre):
        dreptunghi(d, (x - lat / 2, y - inalt / 2), (x + lat / 2, y + inalt / 2), MOV, None, 6, 24)
        text(d, (x, y), c, px, MOV, bold=True)


def randuri_text(d, x, y, randuri):
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.6)


def privirea_73_ori_7():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "73 × 7: privirea înainte", 116, MOV, bold=True)
    text(d, (1754, 300), "Zecile bucății următoare se adună la bucata din stânga", 62, GRI)
    xs = (700, 960, 1220)
    coloane(d, xs, ("sute", "zeci", "unități"), 520, 1330)
    text(d, (130, 700), "7 × 7", 64, ROZ, bold=True, ancora="lm")
    text(d, (130, 1070), "3 × 7", 64, TURCOAZ, bold=True, ancora="lm")
    bucata(d, xs, 1, 49, 700, ROZ, 170)
    bucata(d, xs, 2, 21, 1070, TURCOAZ, 170)
    sageata_sus(d, xs[1], 985, 790, TURCOAZ)
    text(d, (xs[1] + 60, 890), "+2", 56, TURCOAZ, bold=True, ancora="lm")
    linie(d, (560, 1420), (1360, 1420), MOV, 10)
    text(d, (130, 1590), "spun:", 64, MOV, bold=True, ancora="lm")
    casute_rezultat(d, xs, 1590, "511", 150)
    randuri_text(d, 1700, 640, [
        ("1. Câte cifre?", MOV, 76, True),
        ("70 × 7 = 490, deci trei cifre.", GRI, 64, False),
        ("", MOV, 30, False),
        ("2. Mă uit la 21 înainte să spun.", MOV, 76, True),
        ("Cele 2 zeci trec peste 49:", GRI, 64, False),
        ("49 + 2 = 51", TURCOAZ, 90, True),
        ("", MOV, 30, False),
        ("3. Ultima cifră: 1, din 21.", MOV, 76, True),
    ])
    text(d, (1754, 2150), "73 × 7 = 511", 120, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def tabel_trei_bucati(d, bucati, sageti, rezultat):
    """Tabelul cu trei bucăți (stânga, cruce, dreapta) pe coloanele mii, sute, zeci, unități."""
    xs = (560, 790, 1020, 1250)
    coloane(d, xs, ("mii", "sute", "zeci", "unități"), 520, 1560, 170)
    ys = (690, 1020, 1350)
    culori = (ROZ, PORTOCALIU, TURCOAZ)
    for (eticheta, valoare, dupa), y, col, col_u in zip(bucati, ys, culori, (1, 2, 3)):
        text(d, (110, y), eticheta, 56, col, bold=True, ancora="lm")
        bucata(d, xs, col_u, valoare, y, col, 140)
        if dupa:
            text(d, (1400, y), "→ " + dupa, 84, col, bold=True, ancora="lm")
    for col_x, rand, eticheta in sageti:  # săgeata urcă din rândul `rand` în rândul de deasupra
        y_jos, y_sus = ys[rand] - 80, ys[rand - 1] + 80
        sageata_sus(d, xs[col_x], y_jos, y_sus, culori[rand])
        text(d, (xs[col_x] + 50, (y_jos + y_sus) / 2), eticheta, 48, culori[rand], bold=True, ancora="lm")
    linie(d, (440, 1640), (1370, 1640), MOV, 10)
    text(d, (110, 1800), "spun:", 60, MOV, bold=True, ancora="lm")
    casute_rezultat(d, xs, 1800, rezultat, 130, 160, 200)


def o_privire_47_ori_36():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "47 × 36: trei bucăți, o privire", 116, MOV, bold=True)
    text(d, (1754, 300), "Mă uit la toate trei bucățile, apoi spun rezultatul de la prima cifră", 58, GRI)
    tabel_trei_bucati(d, [("stânga", 12, "16"), ("cruce", 45, "49"), ("dreapta", 42, None)],
                      [(2, 2, "+4"), (1, 1, "+4")], "1692")
    randuri_text(d, 2020, 620, [
        ("Stânga: 4 × 3 = 12", ROZ, 60, True),
        ("Cruce: 4 × 6 + 7 × 3 = 45", PORTOCALIU, 60, True),
        ("Dreapta: 7 × 6 = 42", TURCOAZ, 60, True),
        ("", MOV, 30, False),
        ("Controlul: 5 + 4 = 9, sub 10.", MOV, 60, True),
        ("O privire ajunge.", GRI, 60, False),
        ("", MOV, 30, False),
        ("45 + 4 = 49", PORTOCALIU, 76, True),
        ("12 + 4 = 16", ROZ, 76, True),
        ("Spun: 1, 6, 9, 2.", MOV, 76, True),
    ])
    text(d, (1754, 2200), "47 × 36 = 1692", 116, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def a_doua_privire_38_ori_29():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "38 × 29: a doua privire", 116, MOV, bold=True)
    text(d, (1754, 300), "Când unitățile crucii și zecile din dreapta fac 10 sau mai mult, mai trece 1", 56, GRI)
    tabel_trei_bucati(d, [("stânga", 6, "11"), ("cruce", 43, "50"), ("dreapta", 72, None)],
                      [(2, 2, "+7"), (1, 1, "+5, din 50")], "1102")
    randuri_text(d, 2020, 620, [
        ("Stânga: 3 × 2 = 6", ROZ, 60, True),
        ("Cruce: 3 × 9 + 8 × 2 = 43", PORTOCALIU, 60, True),
        ("Dreapta: 8 × 9 = 72", TURCOAZ, 60, True),
        ("", MOV, 30, False),
        ("Controlul: 3 + 7 = 10.", ROZ, 60, True),
        ("Trece încă 1 spre stânga!", ROZ, 60, True),
        ("", MOV, 30, False),
        ("43 + 7 = 50", PORTOCALIU, 76, True),
        ("6 + 5 = 11", ROZ, 76, True),
        ("Spun: 1, 1, 0, 2.", MOV, 76, True),
    ])
    text(d, (1754, 2200), "38 × 29 = 1102", 116, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


# Fișa copilului: (exercițiul, bucățile, câte cifre, rezultatul); primul rând din fiecare parte e modelul.
PARTEA_1 = [("73 × 7", ("49", "21"), "3", "511"), ("46 × 7", None, None, None),
            ("89 × 4", None, None, None), ("37 × 6", None, None, None)]
PARTEA_2 = [("23 × 14", ("2", "11", "12"), "3", "322"), ("31 × 23", None, None, None),
            ("53 × 24", None, None, None), ("35 × 27", None, None, None),
            ("67 × 38", None, None, None), ("28 × 47", None, None, None)]
X_BUCATI = (640, 890, 1140)   # marginea din stânga a căsuțelor pentru bucăți (220 lățime)
X_CIFRE = 1420                # căsuța „câte cifre” (140 lățime)
X_REZ = 1640                  # prima căsuță de rezultat (170 lățime, pas 190)


def rand_fisa(d, y, exercitiu, bucati, nr_bucati, cifre, rezultat, nr_casute):
    model = bucati is not None
    col = GRI if model else MOV
    text(d, (160, y + 80), exercitiu, 78, MOV, bold=True, ancora="lm")
    for k in range(nr_bucati):
        x = X_BUCATI[k]
        dreptunghi(d, (x, y), (x + 220, y + 160), col, None, 6, 24)
        if model:
            text(d, (x + 110, y + 80), bucati[k], 72, GRI, bold=True)
    dreptunghi(d, (X_CIFRE, y), (X_CIFRE + 140, y + 160), col, None, 6, 24)
    if model:
        text(d, (X_CIFRE + 70, y + 80), cifre, 72, GRI, bold=True)
    for k in range(nr_casute):
        x = X_REZ + k * 190
        dreptunghi(d, (x, y), (x + 170, y + 160), col, None, 6, 24)
        if model and k < len(rezultat):
            text(d, (x + 85, y + 80), rezultat[k], 80, GRI, bold=True)


def etichete_fisa(d, y, nume_bucati):
    for k, n in enumerate(nume_bucati):
        text(d, (X_BUCATI[k] + 110, y), n, 40, GRI)
    text(d, (X_CIFRE + 70, y), "cifre", 40, GRI)
    text(d, (X_REZ + 370, y), "rezultatul, de la stânga", 40, GRI)


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Spune de la prima cifră", 100, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 58, MOV, ancora="lm")
    text(d, (160, 430), "Scrie întâi bucățile și câte cifre are rezultatul.", 50, MOV, ancora="lm")
    text(d, (160, 500), "Rezultatul îl scrii cifră cu cifră, de la stânga, fără radieră.", 50, MOV, ancora="lm")
    text(d, (160, 620), "Două cifre × o cifră", 60, MOV, bold=True, ancora="lm")
    etichete_fisa(d, 700, ("bucata 1", "bucata 2"))
    y = 750
    for r, (ex, buc, cif, rez) in enumerate(PARTEA_1):
        if r == 1:
            linie(d, (160, y - 35), (2380, y - 35), GRI_DESCHIS, 4)
        rand_fisa(d, y, ex, buc, 2, cif, rez, 3)
        y += 230
    text(d, (160, y + 60), "Două cifre × două cifre", 60, MOV, bold=True, ancora="lm")
    etichete_fisa(d, y + 140, ("stânga", "cruce", "dreapta"))
    y += 190
    for r, (ex, buc, cif, rez) in enumerate(PARTEA_2):
        if r == 1:
            linie(d, (160, y - 35), (2380, y - 35), GRI_DESCHIS, 4)
        rand_fisa(d, y, ex, buc, 3, cif, rez, 4)
        y += 230
    text(d, (1240, 3330), "Primul rând din fiecare parte e modelul, deja completat.", 40, GRI)
    subsol(d, 2480, 3508)
    return img


CARTONASE = ["67 × 8", "49 × 6", "86 × 7", "38 × 9",
             "32 × 43", "64 × 23", "47 × 68", "48 × 27",
             "27 × 34", "29 × 36", "69 × 47", "76 × 29"]


def cartonase_fara_radiera():
    """12 cartonașe mari, 2 pe rând: profesorul le arată câte trei secunde. Numărul mic din colț e ordinea din ghid."""
    img, d = pagina(A4_PORT)
    lat, inalt, marg, spatiu = 1060, 470, 140, 40
    for i, t in enumerate(CARTONASE):
        x = marg + (i % 2) * (lat + spatiu)
        y = 150 + (i // 2) * (inalt + spatiu)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        text(d, (x + lat / 2, y + inalt / 2), t, 190, MOV, bold=True)
        text(d, (x + 50, y + 60), str(i + 1), 40, GRI, ancora="lm")
    text(d, (1240, 3290), "Se decupează pe liniile gri. Răspunsurile sunt în ghid, la jocul „Fără radieră”.", 40, GRI)
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "2.11 - "
    salveaza([privirea_73_ori_7()], IESIRE / (n + "1 Privirea inainte, 73 ori 7"))
    salveaza([o_privire_47_ori_36()], IESIRE / (n + "2 Trei bucati, o privire, 47 ori 36"))
    salveaza([a_doua_privire_38_ori_29()], IESIRE / (n + "3 A doua privire, 38 ori 29"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, fara radiera"))
    salveaza([cartonase_fara_radiera()], IESIRE / (n + "5 Cartonase pentru jocul Fara radiera"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
