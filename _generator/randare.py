"""Scrie exercițiile generate în fișele de concept și în ghidurile de predare.

Caută în fiecare fișă blocul dintre
``<!-- exercitii:start cod=1.04 seed=104 -->`` și ``<!-- exercitii:end -->``
și îl înlocuiește cu 10 ușor, 10 mediu, 10 greu și 5 orale, cu răspunsurile.
Idempotent: aceeași fișă, același seed, același conținut.

Rulare: ``python -X utf8 randare.py`` (toate fișele) sau ``python -X utf8 randare.py "../Concepte/Treapta 1 - Baza/1.04 - ....md"``.
"""
import pathlib
import re
import sys

from generator import genereaza

CONCEPTE = pathlib.Path(__file__).resolve().parents[1] / "Concepte"
GHIDURI = pathlib.Path(__file__).resolve().parents[1] / "Ghiduri de predare"
MARKER = re.compile(r"<!-- exercitii:start cod=([\d.]+) seed=(\d+) -->.*?<!-- exercitii:end -->", re.S)
TITLU = {"usor": "Ușor", "mediu": "Mediu", "greu": "Greu", "oral": "Orale (profesorul spune, copilul răspunde din cap)"}
CATE = {"usor": 10, "mediu": 10, "greu": 10, "oral": 5}


def bloc(cod, seed, ghid=False):
    antet = ("_Răspunsurile sunt calculate automat, nu scrise de mână._" if ghid else
             "_Generate automat din rețeta de la secțiunea 12; răspunsurile sunt calculate, nu scrise de mână. "
             "Nu se editează aici: se schimbă rețeta în `_generator/generator.py` și se rulează `randare.py`._")
    linii = [f"<!-- exercitii:start cod={cod} seed={seed} -->", antet, ""]
    for nivel in ("usor", "mediu", "greu", "oral"):
        ex = genereaza(cod, nivel, CATE[nivel], seed)
        linii.append(f"### {TITLU[nivel]}")
        linii.append("")
        linii += [f"{i}. {e['enunt']}" for i, e in enumerate(ex, 1)]
        linii.append("")
        linii.append("**Răspunsuri:** " + " · ".join(f"{i}) {e['raspuns']}" for i, e in enumerate(ex, 1)))
        linii.append("")
    linii.append("<!-- exercitii:end -->")
    return "\n".join(linii)


def randeaza(path):
    text = path.read_text(encoding="utf-8")
    if not MARKER.search(text):
        return "fără marker"
    nou = MARKER.sub(lambda m: bloc(m.group(1), int(m.group(2)), path.name.startswith("Ghid ")), text)
    if nou == text:
        return "neschimbat"
    path.write_text(nou, encoding="utf-8")
    return "scris"


if __name__ == "__main__":
    tinte = [pathlib.Path(a) for a in sys.argv[1:]] or sorted(CONCEPTE.rglob("[1-5].*.md")) + sorted(GHIDURI.rglob("Ghid *.md"))
    for p in tinte:
        print(f"{randeaza(p):<12} {p.name}")
