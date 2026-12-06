"""Materialele de printat pentru ghidul 5.03 - Crucea cu litere (înmulțirea binoamelor și pătratul binomului).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_5_03.py``.
Scrie în `Ghiduri de predare/Treapta 5/5.03 - Crucea cu litere/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 5"
          / "5.03 - Crucea cu litere" / "Materiale")
PASI = [("1. Vertical în stânga", ROZ), ("2. În cruce", PORTOCALIU), ("3. Vertical în dreapta", TURCOAZ)]
# nuanțe deschise pentru bucățile grădinii (doar pe ecran)
DESCHIS = {ROZ: "#FBD9E5", PORTOCALIU: "#FDE9C7", TURCOAZ: "#CCEBEF"}


def schema(d, cx, y_sus, dy, sus, jos, pas, px, dx):
    """Doi termeni sus, doi jos, cu liniile pasului (0 stânga, 1 cruce, 2 dreapta)."""
    col = PASI[pas][1]
    xs = (cx - dx, cx + dx)
    active = {0: [(0, 0)], 1: [(0, 1), (1, 0)], 2: [(1, 1)]}[pas]
    folosite = {i for i, _ in active} | {j for _, j in active}
    for i in range(2):
        text(d, (xs[i], y_sus), sus[i], px, col if i in folosite else GRI, bold=True)
        text(d, (xs[i], y_sus + dy), jos[i], px, col if i in folosite else GRI, bold=True)
    for i, j in active:
        if i == j:
            a, b = (xs[i], y_sus + px * 0.55), (xs[j], y_sus + dy - px * 0.55)
        else:  # în cruce: liniile pleacă de lângă termeni, ca să nu-i acopere
            a = (xs[i] + (px * 0.45 if j > i else -px * 0.45), y_sus + px * 0.5)
            b = (xs[j] + (-px * 0.45 if j > i else px * 0.45), y_sus + dy - px * 0.5)
        linie(d, a, b, col, 14)


def aceeasi_cruce():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Aceeași cruce: 13 × 15 și (x + 3)(x + 5)", 108, MOV, bold=True)
    text(d, (1754, 285), "Aceleași trei bucăți: 1, 8, 15. La numere se lipesc, la litere rămân separate.", 58, GRI)
    coloane = [
        (640, "1 × 1 = 1", "x × x = x²", "x²"),
        (1754, "1 × 5 + 3 × 1 = 8", "5x + 3x = 8x", "8x"),
        (2868, "3 × 5 = 15", "3 × 5 = 15", "15"),
    ]
    for k, (cx, calc_nr, calc_lit, bucata) in enumerate(coloane):
        titlu, col = PASI[k]
        dreptunghi(d, (cx - 500, 400), (cx + 500, 2060), col, None, 8, 40)
        text(d, (cx, 490), titlu, 66, col, bold=True)
        text(d, (cx - 440, 590), "cu numere", 44, GRI, ancora="lm")
        schema(d, cx, 680, 250, ("1", "3"), ("1", "5"), k, 120, 130)
        text(d, (cx, 1050), calc_nr, 64, MOV, bold=True)
        linie(d, (cx - 440, 1120), (cx + 440, 1120), GRI_DESCHIS, 6)
        text(d, (cx - 440, 1200), "cu litere", 44, GRI, ancora="lm")
        schema(d, cx, 1290, 250, ("x", "+ 3"), ("x", "+ 5"), k, 110, 160)
        text(d, (cx, 1680), calc_lit, 64, MOV, bold=True)
        text(d, (cx, 1890), bucata, 160, col, bold=True)
    text(d, (1754, 2180), "13 × 15 = 195        (x + 3)(x + 5) = x² + 8x + 15", 84, MOV, bold=True)
    text(d, (1754, 2300), "La x² + 8x + 15 nu se lipește nimic: x² și x nu se adună între ele.", 52, GRI)
    subsol(d, 3508, 2480)
    return img


def cele_doua_verificari():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Două verificări pentru (x + 3)(x + 5) = x² + 8x + 15", 100, MOV, bold=True)
    text(d, (1754, 285), "Pui un număr în locul lui x, în ambele părți. Trebuie să iasă același rezultat.", 58, GRI)
    cutii = [
        (930, TURCOAZ, "x = 10", ["înmulțirea: 13 × 15 = 195", "rezultatul: 100 + 80 + 15 = 195"],
         "Se potrivește: 195 și 195.", "13 × 15 se face cu Vertical și încrucișat.",
         ["Prinde locurile încurcate:", "x² + 15x + 8 dă 258, nu 195.", "Cu x = 1 ar fi dat tot 24."]),
        (2578, ROZ, "x = 1", ["înmulțirea: 4 × 6 = 24", "rezultatul: 1 + 8 + 15 = 24"],
         "Se potrivește: 24 și 24.", "La rezultat aduni doar numerele. E cea mai rapidă.",
         ["Prinde transportul făcut ca pe abac:", "(x + 8)(x + 9) scris 2x² + 7x + 72", "dă 81, nu 90.",
          "Cu x = 10 ar fi dat tot 342."]),
    ]
    for cx, col, titlu, randuri, potrivire, nota, prinde in cutii:
        dreptunghi(d, (cx - 760, 420), (cx + 760, 1920), col, None, 8, 40)
        text(d, (cx, 560), titlu, 150, col, bold=True)
        y = 800
        for r in randuri:
            text(d, (cx, y), r, 72, MOV, bold=True)
            y += 130
        text(d, (cx, 1080), potrivire, 68, col, bold=True)
        text(d, (cx, 1200), nota, 52, GRI)
        linie(d, (cx - 680, 1300), (cx + 680, 1300), GRI_DESCHIS, 6)
        y = 1430
        for i, r in enumerate(prinde):
            text(d, (cx, y), r, 60, col if i == 0 else (GRI if r.startswith("Cu x") else MOV), bold=(i == 0))
            y += 110
    text(d, (1754, 2120), "Le folosești pe amândouă: fiecare prinde ce scapă celeilalte.", 64, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def gradina(d, x0, y0, lat_x, a, b, u, eticheta_a, eticheta_b):
    """Dreptunghiul (x + a)(x + b): x pe orizontală și verticală, a sus-dreapta, b jos."""
    wa, hb = a * u, b * u
    bucati = [
        ((x0, y0), (x0 + lat_x, y0 + lat_x), ROZ, "x²"),
        ((x0 + lat_x, y0), (x0 + lat_x + wa, y0 + lat_x), PORTOCALIU, eticheta_a),
        ((x0, y0 + lat_x), (x0 + lat_x, y0 + lat_x + hb), PORTOCALIU, eticheta_b),
        ((x0 + lat_x, y0 + lat_x), (x0 + lat_x + wa, y0 + lat_x + hb), TURCOAZ, str(a * b)),
    ]
    for (p, q, col, et) in bucati:
        d.rectangle([p[0] * S, p[1] * S, q[0] * S, q[1] * S], fill=DESCHIS[col], outline=col, width=8 * S)
        text(d, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), et, 110 if et == "x²" else 80, col, bold=True)
    # etichetele laturilor
    text(d, (x0 + lat_x / 2, y0 - 60), "x", 80, MOV, bold=True)
    text(d, (x0 + lat_x + wa / 2, y0 - 60), str(a), 80, MOV, bold=True)
    text(d, (x0 - 70, y0 + lat_x / 2), "x", 80, MOV, bold=True)
    text(d, (x0 - 70, y0 + lat_x + hb / 2), str(b), 80, MOV, bold=True)


def gradina_patru_bucati():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Grădina: de unde vin cele patru bucăți", 108, MOV, bold=True)
    text(d, (1754, 285), "Fâșiile portocalii sunt de același fel (ceva ori x), de aceea se adună: asta e crucea.", 58, GRI)
    text(d, (1000, 440), "(x + 3)(x + 5)", 84, MOV, bold=True)
    gradina(d, 420, 620, 800, 5, 3, 75, "5x", "3x")
    text(d, (1000, 1880), "x² + 5x + 3x + 15", 72, MOV, bold=True)
    text(d, (1000, 2010), "= x² + 8x + 15", 84, MOV, bold=True)
    text(d, (2620, 440), "(x + 4)²", 84, MOV, bold=True)
    gradina(d, 2080, 620, 800, 4, 4, 75, "4x", "4x")
    text(d, (2620, 1880), "x² + 4x + 4x + 16", 72, MOV, bold=True)
    text(d, (2620, 2010), "= x² + 8x + 16", 84, MOV, bold=True)
    text(d, (2620, 2130), "La pătrat, fâșiile sunt gemene: dublul lui 4x.", 52, PORTOCALIU, bold=True)
    subsol(d, 3508, 2480)
    return img


FISA = [("(x + 2)(x + 6)", ("x²", "8x", "12"), "12 × 16 = 192 și 100 + 80 + 12 = 192"),
        ("(x + 1)(x + 4)", None, None), ("(x + 3)(x + 7)", None, None), ("(x + 5)(x − 2)", None, None),
        ("(x − 6)(x + 1)", None, None), ("(3x + 1)(x + 2)", None, None), ("(x + 6)²", None, None),
        ("(2x − 5)²", None, None)]


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Crucea cu litere", 104, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 58, MOV, ancora="lm")
    text(d, (160, 440), "Scrie în căsuțe cele trei bucăți: stânga, crucea, dreapta. Cu semnul lor.", 48, MOV, ancora="lm")
    text(d, (160, 515), "Apoi verifică: pune 10 în locul lui x, în înmulțire și în rezultat.", 48, MOV, ancora="lm")
    etichete = ("stânga", "cruce", "dreapta")
    y0, pas_y = 660, 335
    for r, (produs, model, verif) in enumerate(FISA):
        y = y0 + r * pas_y
        if r == 0:
            text(d, (160, y - 40), "Model:", 42, GRI, bold=True, ancora="lm")
        if r == 1:
            linie(d, (160, y - 28), (2320, y - 28), GRI_DESCHIS, 4)
        text(d, (160, y + 75), produs, 76, MOV, bold=True, ancora="lm")
        for k, et in enumerate(etichete):
            x = 900 + k * 480
            dreptunghi(d, (x, y), (x + 400, y + 150), MOV if model is None else GRI, None, 6, 24)
            text(d, (x + 200, y + 185), et, 34, GRI)
            if model:
                text(d, (x + 200, y + 75), model[k], 80, GRI, bold=True)
        if verif:
            text(d, (900, y + 260), "cu x = 10: " + verif, 42, GRI, bold=True, ancora="lm")
        else:
            text(d, (900, y + 260), "cu x = 10:  __________  și  __________", 42, GRI, ancora="lm")
    subsol(d, 2480, 3508)
    return img


PERECHI = [("(x + 2)(x + 6)", "x² + 8x + 12"), ("(x + 4)²", "x² + 8x + 16"), ("(x + 3)(x + 5)", "x² + 8x + 15"),
           ("(x + 4)(x − 3)", "x² + x − 12"), ("(x − 4)(x + 3)", "x² − x − 12"), ("(x + 2)(x − 9)", "x² − 7x − 18"),
           ("(2x + 3)(4x + 1)", "8x² + 14x + 3"), ("(2x + 1)(4x + 3)", "8x² + 10x + 3"), ("(3x − 2)²", "9x² − 12x + 4"),
           ("(x + 5)(x − 5)", "x² − 25")]


def cartonase_perechi():
    """20 de cartonașe: 10 înmulțiri (mov) și 10 rezultate (roz), cu eticheta scrisă, ca să meargă și alb-negru."""
    img, d = pagina(A4_LAT)
    lat, inalt, spatiu = 800, 420, 40
    marg_x = (3508 - 4 * lat - 3 * spatiu) / 2
    toate = [(p, "înmulțirea", MOV) for p, _ in PERECHI] + [(r, "rezultatul", ROZ) for _, r in PERECHI]
    for i, (t, et, col) in enumerate(toate):
        x = marg_x + (i % 4) * (lat + spatiu)
        y = 110 + (i // 4) * (inalt + spatiu)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        text(d, (x + 40, y + 55), et, 36, GRI, ancora="lm")
        text(d, (x + lat / 2, y + inalt / 2 + 20), t, 84, col, bold=True)
    text(d, (1754, 2420), "Se decupează pe liniile gri. Un singur set ajunge pentru 5 copii.", 38, GRI)
    return img


if __name__ == "__main__":
    n = "5.03 - "
    salveaza([aceeasi_cruce()], IESIRE / (n + "1 Aceeasi cruce, cu numere si cu litere"))
    salveaza([cele_doua_verificari()], IESIRE / (n + "2 Doua verificari, x egal 10 si x egal 1"))
    salveaza([gradina_patru_bucati()], IESIRE / (n + "3 Gradina, cele patru bucati"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, crucea cu litere"))
    salveaza([cartonase_perechi()], IESIRE / (n + "5 Cartonase pentru jocul Perechile ascunse"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
