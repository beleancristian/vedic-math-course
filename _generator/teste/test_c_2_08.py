"""Teste pentru 2.08 (folosind valoarea medie). Rulare: ``python -X utf8 -m unittest test_c_2_08 -q``."""
import re
import unittest

from generator import genereaza


def _mijloc(e):
    """(m, d, x, y) pentru un enunț "x × y": mijlocul și distanța până la el."""
    x, y = (int(v) for v in re.fullmatch(r"(\d+) × (\d+)", e["enunt"]).groups())
    return (x + y) // 2, abs(x - y) // 2, x, y


def _2_06(x, y):
    a, b, c, d = x // 10, x % 10, y // 10, y % 10
    return (a == c and b + d == 10) or (b == d and a + c == 10)


class Test_2_08(unittest.TestCase):
    """Folosind valoarea medie."""

    def _verifica(self, e):
        m, d, x, y = _mijloc(e)
        self.assertEqual((x + y) % 2, 0, e)
        self.assertEqual(e["raspuns"], f"{x * y} ({m * m} − {d * d})", e)
        self.assertEqual(x * y, m * m - d * d, e)
        return m, d, x, y

    def test_usor_si_oral_zeci_rotunde(self):
        for nivel, dmax, n in (("usor", 5, 30), ("oral", 3, 15)):
            for e in genereaza("2.08", nivel, n, seed=3):
                m, d, x, y = self._verifica(e)
                self.assertTrue(m % 10 == 0 and 20 <= m <= 90 and 1 <= d <= dmax, e)
                self.assertFalse(_2_06(x, y), e)

    def test_mediu_mijloc_terminat_in_5_fara_cazuri_2_06(self):
        for e in genereaza("2.08", "mediu", 30, seed=3):
            m, d, x, y = self._verifica(e)
            self.assertTrue(m % 10 == 5 and 25 <= m <= 95 and 6 <= d <= 9, e)
            self.assertFalse(_2_06(x, y), e)

    def test_greu_cele_trei_familii(self):
        familii = set()
        for e in genereaza("2.08", "greu", 30, seed=3):
            m, d, x, y = self._verifica(e)
            if m >= 100 and m % 100 == 0:
                familii.add("sute")
                self.assertTrue(200 <= m <= 900 and 1 <= d <= 9, e)
            elif m >= 100:
                familii.add("cincizeci")
                self.assertTrue(m % 100 == 50 and 150 <= m <= 950 and 1 <= d <= 9, e)
            else:
                familii.add("zeci")
                self.assertTrue(m % 10 == 0 and 20 <= m <= 90 and 6 <= d <= 9, e)
        self.assertEqual(familii, {"sute", "cincizeci", "zeci"})

    def test_factorii_apar_in_ambele_ordini(self):
        ordini = {_mijloc(e)[2] < _mijloc(e)[3] for e in genereaza("2.08", "usor", 30, seed=3)}
        self.assertEqual(ordini, {True, False})


if __name__ == "__main__":
    unittest.main()
