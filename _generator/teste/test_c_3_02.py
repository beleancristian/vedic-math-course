"""Teste pentru 3.02 (împărțirea la 4 și 8 prin înjumătățire). Rulare: ``python -X utf8 -m unittest test_c_3_02 -q``."""
import re
import unittest
from fractions import Fraction

from generator import genereaza


def _impartire(e):
    m = re.fullmatch(r"(\d+) ÷ (\d+)", e["enunt"])
    return int(m.group(1)), int(m.group(2))


class Test_3_02(unittest.TestCase):
    """Împărțirea la 4 și 8 prin înjumătățire."""

    def test_usor_si_oral_la_4_exact(self):
        for nivel, hi, n in (("usor", 196, 30), ("oral", 148, 15)):
            for e in genereaza("3.02", nivel, n, seed=3):
                a, d = _impartire(e)
                self.assertTrue(d == 4 and 44 <= a <= hi and a % 4 == 0, e)
                self.assertEqual(e["raspuns"], str(a // 4), e)

    def test_mediu_la_8_exact(self):
        for e in genereaza("3.02", "mediu", 30, seed=3):
            a, d = _impartire(e)
            self.assertTrue(d == 8 and 88 <= a <= 800 and a % 8 == 0, e)
            self.assertEqual(e["raspuns"], str(a // 8), e)

    def test_greu_rest_la_4_si_patru_cifre_la_8(self):
        familii = set()
        for e in genereaza("3.02", "greu", 30, seed=3):
            m = re.fullmatch(r"Câtul și restul: (\d+) ÷ 4", e["enunt"])
            if m:
                a = int(m.group(1))
                familii.add("rest")
                self.assertTrue(101 <= a <= 999 and a % 4, e)
                self.assertNotIn(",", e["raspuns"], e)
                self.assertEqual(e["raspuns"], f"{a // 4} rest {a % 4}", e)
            else:
                a, d = _impartire(e)
                familii.add("opt")
                self.assertTrue(d == 8 and 1000 <= a <= 9999 and a % 8 == 0, e)
                self.assertEqual(e["raspuns"], str(a // 8), e)
        self.assertEqual(familii, {"rest", "opt"})


if __name__ == "__main__":
    unittest.main()
