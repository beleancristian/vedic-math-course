"""Teste pentru 5.03 - Înmulțirea binoamelor și pătratul binomului. Rulare: ``python -X utf8 -m unittest test_c_5_03 -q``."""
import re
import unittest
from math import gcd

from generator import genereaza

BINOM = r"\((\d*)x ([+−]) (\d+)\)"


def _binoame(enunt):
    """Lista de binoame (p, m) din enunț; la pătrat, binomul apare de două ori."""
    gasite = [(int(p or 1), int(n) if s == "+" else -int(n)) for p, s, n in re.findall(BINOM, enunt)]
    if enunt.endswith("²"):
        gasite = gasite * 2
    return gasite


def _coeficienti(text):
    """„6x² − 19x + 10" -> (6, −19, 10)."""
    coef = {2: 0, 1: 0, 0: 0}
    for semn, numar, lit in re.findall(r"(^|[+−] )(\d*)(x²|x|)(?= [+−] |$)", text):
        s = -1 if "−" in semn else 1
        grad = {"x²": 2, "x": 1, "": 0}[lit]
        coef[grad] = s * int(numar or 1)
    return coef[2], coef[1], coef[0]


def _inmulteste(binoame):
    (p, m), (q, n) = binoame
    return p * q, p * n + m * q, m * n


class Test_5_03(unittest.TestCase):
    """Răspunsul se compară coeficient cu coeficient cu produsul recalculat, apoi și prin înlocuire (x = 1 și x = 10)."""

    def _verifica(self, e):
        b = _binoame(e["enunt"])
        self.assertEqual(len(b), 2, e)
        a2, a1, a0 = _coeficienti(e["raspuns"])
        self.assertEqual((a2, a1, a0), _inmulteste(b), e)
        (p, m), (q, n) = b
        for x in (1, 10):
            self.assertEqual(a2 * x * x + a1 * x + a0, (p * x + m) * (q * x + n), (e, x))
        self.assertNotIn("-", e["raspuns"], e)
        self.assertIsNone(re.search(r"(?<!\d)1x", e["raspuns"]), e)
        self.assertNotIn("+ −", e["raspuns"], e)
        return b

    def test_toate_nivelurile_se_verifica(self):
        for nivel in ("usor", "mediu", "greu", "oral"):
            for e in genereaza("5.03", nivel, 15 if nivel == "oral" else 30, seed=2):
                self._verifica(e)

    def test_usor_si_oral_x_plus_a_ori_x_plus_b(self):
        for nivel, hi, n in (("usor", 9, 30), ("oral", 7, 15)):
            for e in genereaza("5.03", nivel, n, seed=3):
                (p, m), (q, k) = self._verifica(e)
                self.assertTrue(p == q == 1 and 1 <= m < k <= hi, e)

    def test_mediu_semne_diferite_si_coeficienti(self):
        familii = set()
        for e in genereaza("5.03", "mediu", 40, seed=3):
            (p, m), (q, n) = self._verifica(e)
            if p == q == 1:
                familii.add("semne")
                self.assertTrue(1 <= m <= 9 and -9 <= n <= -1 and m != -n, e)
            else:
                familii.add("coeficienti")
                self.assertTrue(1 <= p <= 5 and 2 <= q <= 5 and 1 <= m <= 9 and 1 <= n <= 9, e)
                self.assertTrue(gcd(p, m) == 1 and gcd(q, n) == 1 and (p, m) < (q, n), e)
        self.assertEqual(familii, {"semne", "coeficienti"})

    def test_greu_patrate_prin_duplex(self):
        familii = set()
        for e in genereaza("5.03", "greu", 45, seed=3):
            self.assertTrue(e["enunt"].endswith("²"), e)
            (p, m), _ = self._verifica(e)
            a2, a1, a0 = _coeficienti(e["raspuns"])
            self.assertEqual((a2, a1, a0), (p * p, 2 * p * m, m * m), e)  # duplexurile
            if p == 1:
                familii.add("x ± a")
                self.assertTrue(2 <= abs(m) <= 12, e)
            elif m > 0:
                familii.add("ax + b")
                self.assertTrue(2 <= p <= 5 and 1 <= m <= 9 and gcd(p, m) == 1, e)
            else:
                familii.add("ax − b")
                self.assertTrue(2 <= p <= 5 and 1 <= -m <= 9 and gcd(p, -m) == 1, e)
        self.assertEqual(familii, {"x ± a", "ax + b", "ax − b"})

    def test_cititorul_de_polinoame(self):
        self.assertEqual(_coeficienti("x² + 8x + 15"), (1, 8, 15))
        self.assertEqual(_coeficienti("6x² − 19x + 10"), (6, -19, 10))
        self.assertEqual(_coeficienti("x² + x − 12"), (1, 1, -12))
        self.assertEqual(_coeficienti("25x² − 70x + 49"), (25, -70, 49))


if __name__ == "__main__":
    unittest.main()
