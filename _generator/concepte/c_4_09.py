"""4.09 - Rădăcina pătrată a pătratelor perfecte: prima parte din „cel mai mare pătrat cuprins", ultima cifră din ultima cifră."""
from nucleu import _fara_zero_final, concept


def _radical(r):
    return {"enunt": f"√{r * r}", "raspuns": str(r)}


@concept("4.09")
def ex_4_09(nivel, rng, i=0):
    """Rădăcina pătrată a unui pătrat perfect, prin primul cu primul și ultimul cu ultimul.

    Ușor: √(r²), r în 11..49, fără 0 final (pătrate de 3 și 4 cifre, prima cifră 1..4).
    Mediu: √(r²), r în 51..99, fără 0 final (pătrate de 4 cifre, prima cifră 5..9).
    Greu: √(r²), r în 101..316, fără 0 final (pătrate de 5 cifre; prima parte, de două cifre,
          din tabelul pătratelor 10..31).
    Oral: pe rând (i % 2): √(r²) cu r în 2..12; √(r²) cu r zece rotundă, 20..90.
    Se exclude: r terminat în 0 la ușor, mediu și greu (pătratul se termină în 00, fără alegere).
    Răspunsul: r.
    """
    if nivel == "oral":
        r = rng.randint(2, 12) if i % 2 == 0 else rng.randint(2, 9) * 10
        return _radical(r)
    lo, hi = {"usor": (11, 49), "mediu": (51, 99), "greu": (101, 316)}[nivel]
    return _radical(_fara_zero_final(rng, lo, hi))
