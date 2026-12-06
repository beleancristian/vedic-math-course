"""2.08 - Folosind valoarea medie: (m − d) × (m + d) = m² − d², cu m un număr al cărui pătrat îl știi din cap."""
from nucleu import concept


@concept("2.08")
def ex_2_08(nivel, rng, i=0):
    """Produsul a două numere la aceeași distanță d de mijlocul m: m² − d².

    Ușor: m zece rotundă în 20..90, d în 1..5.
    Mediu: m terminat în 5, în 25..95, d în 6..9 (cu d mai mic, perechea ar fi un caz pentru 2.06).
    Greu: trei familii, pe rând (i % 3): m sută rotundă în 200..900, d în 1..9;
          m terminat în 50, în 150..950, d în 1..9; m zece rotundă în 20..90 (deci și 50), d în 6..9.
    Oral: m zece rotundă în 20..90, d în 1..3.
    Factorii apar în ordine întâmplătoare. Răspunsul: produsul, cu scăderea m² − d² în paranteză.
    """
    if nivel == "oral":
        m, d = 10 * rng.randint(2, 9), rng.randint(1, 3)
    elif nivel == "usor":
        m, d = 10 * rng.randint(2, 9), rng.randint(1, 5)
    elif nivel == "mediu":
        m, d = 10 * rng.randint(2, 9) + 5, rng.randint(6, 9)
    else:
        familie = i % 3
        if familie == 0:
            m, d = 100 * rng.randint(2, 9), rng.randint(1, 9)
        elif familie == 1:
            m, d = 100 * rng.randint(1, 9) + 50, rng.randint(1, 9)
        else:
            m, d = 10 * rng.randint(2, 9), rng.randint(6, 9)
    x, y = m - d, m + d
    if rng.random() < 0.5:
        x, y = y, x
    return {"enunt": f"{x} × {y}", "raspuns": f"{x * y} ({m * m} − {d * d})"}
