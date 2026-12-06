"""Teste pentru 5.04 - Factorizarea trinoamelor simple. Rulare: ``python -X utf8 -m unittest test_c_5_04 -q``."""
import re
import unittest
from math import gcd

from generator import genereaza

BINOM = r"\((\d*)x ([+−]) (\d+)\)"


def _coeficienti(text):
    """„6x² − 19x + 10" -> (6, −19, 10)."""
    coef = {2: 0, 1: 0, 0: 0}
    for semn, numar, lit in re.findall(r"(^|[+−] )(\d*)(x²|x|)(?= [+−] |$)", text):
        coef[{"x²": 2, "x": 1, "": 0}[lit]] = (-1 if "−" in semn else 1) * int(numar or 1)
    return coef[2], coef[1], coef[0]


def _factori(raspuns):
    """„(2x + 1)(x + 3)" -> [(2, 1), (1, 3)]; răspunsul trebuie să fie exact două binoame lipite."""
    gasite = re.findall(BINOM, raspuns)
    assert "".join(f"({p}x {s} {n})" for p, s, n in gasite) == raspuns, raspuns
    return [(int(p or 1), int(n) if s == "+" else -int(n)) for p, s, n in gasite]


class Test_5_04(unittest.TestCase):
    """Factorii din răspuns, înmulțiți înapoi, trebuie să dea exact trinomul din enunț."""

    def _verifica(self, e):
        a, b, c = _coeficienti(e["enunt"])
        f = _factori(e["raspuns"])
        self.assertEqual(len(f), 2, e)
        (p, m), (q, n) = f
        self.assertEqual((p * q, p * n + m * q, m * n), (a, b, c), e)
        for x in (1, 10):
            self.assertEqual(a * x * x + b * x + c, (p * x + m) * (q * x + n), (e, x))
        self.assertNotEqual((p, m), (q, n), e)  # fără pătrate
        self.assertNotIn("-", e["enunt"] + e["raspuns"], e)
        return (a, b, c), f

    def test_toate_nivelurile_se_verifica(self):
        for nivel in ("usor", "mediu", "greu", "oral"):
            for e in genereaza("5.04", nivel, 15 if nivel == "oral" else 30, seed=2):
                self._verifica(e)

    def test_usor_si_oral_doar_plusuri(self):
        for nivel, hi, n in (("usor", 9, 30), ("oral", 7, 15)):
            for e in genereaza("5.04", nivel, n, seed=3):
                (a, b, c), [(p, m), (q, k)] = self._verifica(e)
                self.assertTrue(a == p == q == 1 and 1 <= m < k <= hi, e)

    def test_mediu_semne_mixte(self):
        familii = set()
        for e in genereaza("5.04", "mediu", 40, seed=3):
            (a, b, c), [(p, m), (q, n)] = self._verifica(e)
            self.assertTrue(a == p == q == 1 and 1 <= abs(m) <= 9 and 1 <= abs(n) <= 9, e)
            if c > 0:
                familii.add("minus minus")
                self.assertTrue(b < 0 and m < 0 and n < 0, e)
            else:
                familii.add("plus minus")
                self.assertTrue(m > 0 > n and b != 0, e)
        self.assertEqual(familii, {"minus minus", "plus minus"})

    def test_greu_coeficient_la_x_patrat(self):
        for e in genereaza("5.04", "greu", 40, seed=3):
            (a, b, c), [(p, m), (q, n)] = self._verifica(e)
            self.assertTrue(2 <= a <= 5 and b > 0 and c > 0, e)
            self.assertTrue(1 <= m <= 9 and 1 <= n <= 9 and gcd(p, m) == 1 and gcd(q, n) == 1, e)
            self.assertEqual(gcd(gcd(a, b), c), 1, e)
            self.assertGreaterEqual(p, q, e)

    def test_cititorii(self):
        self.assertEqual(_coeficienti("x² − x − 42"), (1, -1, -42))
        self.assertEqual(_factori("(2x + 1)(x − 3)"), [(2, 1), (1, -3)])


if __name__ == "__main__":
    unittest.main()
