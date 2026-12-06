"""Teste pentru 4.06 (pătratul numerelor apropiate de 50). Rulare: ``python -X utf8 -m unittest test_c_4_06 -q``."""
import re
import unittest
from fractions import Fraction

from generator import genereaza


def _numar(e):
    m = re.fullmatch(r"(\d+(?:,\d)?)²", e["enunt"])
    return Fraction(m.group(1).replace(",", "."))


class Test_4_06(unittest.TestCase):
    """Pătratul numerelor apropiate de 50."""

    def _verifica(self, e):
        x = _numar(e)
        self.assertEqual(Fraction(e["raspuns"].replace(",", ".")), x * x, e)
        return x

    def test_usor_distanta_de_o_cifra_fata_de_50_si_500(self):
        centre = set()
        for e in genereaza("4.06", "usor", 30, seed=3):
            n = int(self._verifica(e))
            c = 50 if n < 100 else 500
            centre.add(c)
            self.assertTrue(1 <= abs(n - c) <= 9 and n % 10, e)
        self.assertEqual(centre, {50, 500})

    def test_mediu_distanta_11_19(self):
        centre = set()
        for e in genereaza("4.06", "mediu", 30, seed=3):
            n = int(self._verifica(e))
            c = 50 if n < 100 else 500
            centre.add(c)
            self.assertTrue(11 <= abs(n - c) <= 19 and n % 10, e)
        self.assertEqual(centre, {50, 500})

    def test_greu_zecimale_langa_5(self):
        for e in genereaza("4.06", "greu", 30, seed=3):
            x = self._verifica(e)
            self.assertIn(",", e["enunt"], e)
            n = int(x * 10)
            self.assertTrue(31 <= n <= 69 and n % 10, e)
            self.assertRegex(e["raspuns"], r"^\d+,\d\d$", e)

    def test_oral_41_59(self):
        for e in genereaza("4.06", "oral", 15, seed=3):
            n = int(self._verifica(e))
            self.assertTrue(41 <= n <= 59 and n != 50, e)


if __name__ == "__main__":
    unittest.main()
