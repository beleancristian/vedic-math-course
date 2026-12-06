"""Materialele de printat pentru ghidul 3.10 - Verificarea împărțirii prin suma cifrelor.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_3_10.py``.
Scrie în `Ghiduri de predare/Treapta 3/3.10 - Verificarea impartirii prin suma cifrelor/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   cerc, dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 3"
          / "3.10 - Verificarea impartirii prin suma cifrelor" / "Materiale")

# Ștampila inspectorului: zece împărțiri „rezolvate” (deîmpărțit, împărțitor, cât, rest, tip).
# bine = corectă; prinsa = greșeală pe care verificarea o prinde; rest = rest prea mare (scapă);
# inversat = două cifre ale câtului inversate (scapă). Ordinea e fixă, amestecată.
CARTONASE = [
    (845, 6, 140, 5, "bine"),
    (963, 4, 250, 3, "prinsa"),
    (1234, 5, 246, 4, "bine"),
    (3000, 41, 72, 48, "rest"),
    (2750, 8, 343, 6, "bine"),
    (4567, 12, 380, 5, "prinsa"),
    (5321, 23, 231, 8, "bine"),
    (6789, 25, 721, 14, "inversat"),
    (6250, 7, 882, 6, "prinsa"),
    (7000, 64, 109, 24, "bine"),
]


def cifra(n):
    """Suma cifrelor redusă la o cifră, cu 9 în loc de 0."""
    return 9 if n % 9 == 0 else n % 9


def control(D, d, q, r):
    return cifra(cifra(q) * cifra(d) + cifra(r)) if r else cifra(cifra(q) * cifra(d)), cifra(D)


def verifica_cartonasele():
    for D, d, q, r, tip in CARTONASE:
        a, b = control(D, d, q, r)
        corect = (D // d, D % d)
        if tip == "bine":
            assert (q, r) == corect, (D, d)
        elif tip == "prinsa":
            assert (q, r) != corect and a != b, (D, d)
        elif tip == "rest":
            assert q * d + r == D and r >= d and a == b, (D, d)
        elif tip == "inversat":
            assert (q, r) != corect and a == b and sorted(str(q)) == sorted(str(corect[0])), (D, d)
        if tip != "prinsa":
            assert a == b, (D, d)
        print(f"{D} ÷ {d} face {q} rest {r}: {tip}; cifre cât {cifra(q)}, împ. {cifra(d)}, rest {cifra(r) if r else 0}, "
              f"trebuie {a}, deîmp. {b}; corect {corect[0]} rest {corect[1]}")


def randuri_centrate(d, x, y, lat, inalt, randuri):
    """randuri: (text, px, culoare, bold); le centrează pe verticală în caseta dată."""
    inaltimi = [int(px * 1.5) for _, px, _, _ in randuri]
    yy = y + (inalt - sum(inaltimi)) / 2
    for (t, px, c, b), h in zip(randuri, inaltimi):
        if t:
            text(d, (x + lat / 2, yy + h / 2), t, px, c, bold=b)
        yy += h


def cei_sase_pasi():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Verificarea împărțirii prin suma cifrelor", 110, MOV, bold=True)
    text(d, (1754, 300), "4321 ÷ 73 face 59 rest 14. E corect?", 80, ROZ, bold=True)
    carduri = [
        (ROZ, ["Restul e mai mic", "decât împărțitorul?"],
         [("14 e mai mic decât 73.", 72, MOV, True), ("Da. Mergi mai departe.", 60, ROZ, True)]),
        (TURCOAZ, ["Aduni cifrele câtului", "și ale împărțitorului"],
         [("59:  5 + 9 = 14, adică 5", 70, MOV, True), ("73:  7 + 3 = 10, adică 1", 70, MOV, True)]),
        (PORTOCALIU, ["Le înmulțești"],
         [("5 × 1 = 5", 120, MOV, True)]),
        (MOV, ["Aduni cifrele restului"],
         [("14 dă 5", 76, MOV, True), ("5 + 5 = 10, adică 1", 76, MOV, True), ("Trebuie să dea 1.", 64, ROZ, True)]),
        (TURCOAZ, ["Aduni cifrele", "deîmpărțitului"],
         [("4 + 3 + 2 + 1 = 10", 76, MOV, True), ("adică 1", 76, MOV, True), ("Deîmpărțitul dă 1.", 64, TURCOAZ, True)]),
        (VERDE, ["Compari"],
         [("1 și 1", 140, VERDE, True), ("Se potrivește:", 60, MOV, False), ("aproape sigur bine.", 60, MOV, False)]),
    ]
    lat, inalt = 1016, 900
    for idx, (col, titlu, randuri) in enumerate(carduri):
        x = 150 + (idx % 3) * (lat + 80)
        y = 420 + (idx // 3) * (inalt + 60)
        dreptunghi(d, (x, y), (x + lat, y + inalt), col, None, 10, 40)
        cerc(d, (x + 110, y + 120), 64, col, col, 4)
        text(d, (x + 110, y + 120), str(idx + 1), 80, ALB, bold=True)
        if len(titlu) == 1:
            text(d, (x + 200, y + 120), titlu[0], 56, col, bold=True, ancora="lm")
        else:
            text(d, (x + 200, y + 88), titlu[0], 52, col, bold=True, ancora="lm")
            text(d, (x + 200, y + 152), titlu[1], 52, col, bold=True, ancora="lm")
        randuri_centrate(d, x, y + 230, lat, inalt - 260, randuri)
    subsol(d, 3508, 2480)
    return img


def prinde_si_scapa():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Ce prinde și ce scapă verificarea", 110, MOV, bold=True)
    panouri = [
        (ROZ, "O prinde", [
            ("4321 ÷ 73 face 69 rest 14?", 72, MOV, True),
            ("69 dă 6, 73 dă 1, 14 dă 5.", 58, MOV, False),
            ("6 × 1 + 5 = 11, adică 2.  4321 dă 1.", 58, MOV, False),
            ("2 și 1: sigur e greșit.", 66, ROZ, True),
        ]),
        (PORTOCALIU, "Scapă: restul e prea mare", [
            ("4321 ÷ 73 face 58 rest 87?", 72, MOV, True),
            ("58 dă 4, 73 dă 1, 87 dă 6.", 58, MOV, False),
            ("4 × 1 + 6 = 10, adică 1.  4321 dă 1.", 58, MOV, False),
            ("Se potrivește, dar 87 e mai mare decât 73.", 58, PORTOCALIU, True),
            ("Corect e 59 rest 14.", 52, GRI, False),
        ]),
        (PORTOCALIU, "Scapă: cifrele câtului inversate", [
            ("4321 ÷ 73 face 95 rest 14?", 72, MOV, True),
            ("95 dă 5, la fel ca 59.", 58, MOV, False),
            ("Se potrivește, dar e prea mult:", 58, PORTOCALIU, True),
            ("70 × 90 = 6300, mult peste 4321.", 58, PORTOCALIU, True),
            ("Corect e 59 rest 14.", 52, GRI, False),
        ]),
        (TURCOAZ, "Scapă: împărțitorul dă 9", [
            ("2301 ÷ 9 face 256 rest 6?", 72, MOV, True),
            ("256 dă 4.  4 × 9 = 36, adică 9.", 58, MOV, False),
            ("9 + 6 = 15, adică 6.  2301 dă 6.", 58, MOV, False),
            ("Se potrivește, dar corect e 255 rest 6.", 58, TURCOAZ, True),
            ("Aici verificarea nu vede câtul.", 52, GRI, False),
        ]),
    ]
    lat, inalt = 1564, 880
    for idx, (col, titlu, randuri) in enumerate(panouri):
        x = 150 + (idx % 2) * (lat + 80)
        y = 290 + (idx // 2) * (inalt + 50)
        dreptunghi(d, (x, y), (x + lat, y + inalt), col, None, 10, 40)
        text(d, (x + lat / 2, y + 100), titlu, 72, col, bold=True)
        randuri_centrate(d, x, y + 180, lat, inalt - 200, randuri)
    text(d, (1754, 2250), "Întâi restul, apoi cifrele. Dacă împărțitorul dă 9, înmulțești.", 72, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def stampila(d, x, y, lat, inalt, aprobat):
    col = VERDE if aprobat else ROZ
    dreptunghi(d, (x, y), (x + lat, y + inalt), col, None, 12, 30)
    dreptunghi(d, (x + 22, y + 22), (x + lat - 22, y + inalt - 22), col, None, 5, 20)
    cx, cy = x + 150, y + inalt / 2
    if aprobat:
        d.line([((cx - 55) * S, cy * S), ((cx - 15) * S, (cy + 45) * S), ((cx + 60) * S, (cy - 50) * S)],
               fill=col, width=18 * S, joint="curve")
    else:
        linie(d, (cx - 50, cy - 50), (cx + 50, cy + 50), col, 18)
        linie(d, (cx - 50, cy + 50), (cx + 50, cy - 50), col, 18)
    text(d, (x + lat / 2 + 70, cy), "APROBAT" if aprobat else "RESPINS", 84, col, bold=True)


def cartonase_inspector():
    pagini = []
    img, d = pagina(A4_PORT)
    text(d, (1240, 110), "Ștampila inspectorului", 72, MOV, bold=True)
    lat, inalt, sp = 1090, 580, 45
    for i, (D, dd, q, r, _) in enumerate(CARTONASE):
        x = 125 + (i % 2) * (lat + sp)
        y = 200 + (i // 2) * (inalt + sp)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        text(d, (x + 50, y + 60), str(i + 1), 44, GRI, ancora="lm")
        text(d, (x + lat / 2, y + 140), f"{D} ÷ {dd}", 104, MOV, bold=True)
        rest = f"rest {r}" if r else "fără rest"
        text(d, (x + lat / 2, y + 275), f"face {q} {rest}", 80, MOV, bold=True)
        casute = ["cât", "împărțitor", "rest", "deîmpărțit"]
        w = 210
        x0 = x + (lat - 4 * w - 3 * 30) / 2
        for j, et in enumerate(casute):
            xc = x0 + j * (w + 30)
            dreptunghi(d, (xc, y + 345), (xc + w, y + 475), GRI, None, 4, 16)
            text(d, (xc + w / 2, y + 525), et, 36, GRI)
    text(d, (1240, 3440), "Se decupează pe liniile gri. În căsuțe: cifra pe care o dă fiecare număr.", 40, GRI)
    pagini.append(img)

    img, d = pagina(A4_PORT)
    text(d, (1240, 110), "Ștampilele (câte două din fiecare, de copil)", 64, MOV, bold=True)
    lat, inalt = 1060, 260
    for rand in range(10):
        y = 230 + rand * (inalt + 60)
        stampila(d, 150, y, lat, inalt, True)
        stampila(d, 150 + lat + 60, y, lat, inalt, False)
    text(d, (1240, 3440), "Se decupează pe conturul gros.", 40, GRI)
    pagini.append(img)
    return pagini


def fisa_copilului():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Tabelul verificărilor", 100, MOV, bold=True)
    text(d, (150, 280), "Numele: ______________________", 56, MOV, ancora="lm")
    text(d, (150, 380), "În fiecare căsuță scrii cifra pe care o dă numărul, adunând cifrele. Primul rând e un exemplu.",
         50, MOV, ancora="lm")
    coloane = [150, 1150, 1440, 1720, 2020, 2300, 2580, 2940, 3358]
    capete = [("Împărțirea",), ("restul e", "mai mic?"), ("câtul", "dă"), ("împărțitorul", "dă"), ("restul", "dă"),
              ("trebuie", "să dea"), ("deîmpărțitul", "dă"), ("bine sau", "greșit?")]
    y_sus, h_cap, h, n = 470, 170, 172, 10
    y_jos = y_sus + h_cap + h * n
    dreptunghi(d, (coloane[0], y_sus), (coloane[-1], y_jos), MOV, None, 6, 20)
    linie(d, (coloane[0], y_sus + h_cap), (coloane[-1], y_sus + h_cap), MOV, 6)
    for xc in coloane[1:-1]:
        linie(d, (xc, y_sus), (xc, y_jos), GRI, 4)
    for i, cap in enumerate(capete):
        xm = (coloane[i] + coloane[i + 1]) / 2
        if len(cap) == 1:
            text(d, (xm, y_sus + h_cap / 2), cap[0], 46, MOV, bold=True)
        else:
            text(d, (xm, y_sus + 58), cap[0], 38, MOV, bold=True)
            text(d, (xm, y_sus + 112), cap[1], 38, MOV, bold=True)
    exemplu = ["4321 ÷ 73 face 59 rest 14", "da", "5", "1", "5", "1", "1", "bine"]
    for j in range(n):
        y = y_sus + h_cap + j * h
        if j:
            linie(d, (coloane[0], y), (coloane[-1], y), GRI, 3)
        text(d, (coloane[0] + 30, y + h / 2), f"{j + 1}.", 44, GRI, ancora="lm")
        if j == 0:
            for i, t in enumerate(exemplu):
                xm = (coloane[i] + coloane[i + 1]) / 2 + (35 if i == 0 else 0)
                text(d, (xm, y + h / 2), t, 46 if i == 0 else 54, GRI, bold=True)
    subsol(d, 3508, 2480)
    return img


if __name__ == "__main__":
    verifica_cartonasele()
    n = "3.10 - "
    salveaza([cei_sase_pasi()], IESIRE / (n + "1 Verificarea in sase pasi"))
    salveaza([prinde_si_scapa()], IESIRE / (n + "2 Ce prinde si ce scapa"))
    salveaza(cartonase_inspector(), IESIRE / (n + "3 Cartonase pentru Stampila inspectorului"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, tabelul verificarilor"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
