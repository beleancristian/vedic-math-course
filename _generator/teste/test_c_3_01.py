"""Teste pentru 3.01 (împărțirea la 5, 25, 50). Rulare: ``python -X utf8 -m unittest test_c_3_01 -q``."""
import re
import unittest
from fractions import Fraction

from generator import genereaza


def _impartire(e):
    m = re.fullmatch(r"(\d+) ÷ (\d+)", e["enunt"])
    return int(m.group(1)), int(m.group(2))


def _valoare(raspuns):
    return Fraction(raspuns.replace(",", "."))


class Test_3_01(unittest.TestCase):
    """Împărțirea la 10, 100, 5, 25, 50."""

    def test_usor_si_oral_la_5_exact_peste_tabla(self):
        for nivel, hi, n in (("usor", 495, 30), ("oral", 195, 15)):
            for e in genereaza("3.01", nivel, n, seed=3):
                a, d = _impartire(e)
                self.assertEqual(d, 5, e)
                self.assertTrue(55 <= a <= hi and a % 5 == 0 and a % 100, e)
                self.assertEqual(e["raspuns"], str(a // 5), e)

    def test_mediu_la_25_si_50_exact_fara_sute_rotunde(self):
        divizori = set()
        for e in genereaza("3.01", "mediu", 30, seed=3):
            a, d = _impartire(e)
            divizori.add(d)
            self.assertIn(d, (25, 50), e)
            self.assertTrue(a % d == 0 and a % 100, e)
            self.assertTrue(175 <= a <= 2000 if d == 25 else 150 <= a <= 3950, e)
            self.assertEqual(e["raspuns"], str(a // d), e)
        self.assertEqual(divizori, {25, 50})

    def test_greu_cat_si_rest_fara_virgula_la_cele_trei_impartiri(self):
        divizori = set()
        for e in genereaza("3.01", "greu", 30, seed=3):
            m = re.fullmatch(r"Câtul și restul: (\d+) ÷ (\d+)", e["enunt"])
            self.assertIsNotNone(m, e)
            a, d = int(m.group(1)), int(m.group(2))
            divizori.add(d)
            lo, hi = {5: (51, 999), 25: (26, 399), 50: (51, 999)}[d]
            self.assertTrue(lo <= a <= hi and a % d, e)
            self.assertNotIn(",", e["raspuns"], e)
            self.assertEqual(e["raspuns"], f"{a // d} rest {a % d}", e)
        self.assertEqual(divizori, {5, 25, 50})


if __name__ == "__main__":
    unittest.main()
