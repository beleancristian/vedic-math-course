"""Teste pentru 2.15 (proporțional și numere deghizate). Rulare: ``python -X utf8 -m unittest test_c_2_15 -q``."""
import re
import unittest
from fractions import Fraction

from generator import genereaza


def _factori(e):
    x, y = re.fullmatch(r"([\d,]+) × (\d+)", e["enunt"]).groups()
    return Fraction(x.replace(",", ".")), int(y), x


def _valoare(raspuns):
    return Fraction(raspuns.split()[0].replace(",", "."))


def _pereche(raspuns):
    """Perechea din paranteză, "(70 × 9)" -> (70, 9), sau None."""
    m = re.search(r"\((\d+) × (\d+)\)", raspuns)
    return (int(m.group(1)), int(m.group(2))) if m else None


class Test_2_15(unittest.TestCase):
    """Proporțional și numere deghizate."""

    def test_usor_un_factor_terminat_in_5_celalalt_par(self):
        for e in genereaza("2.15", "usor", 30, seed=3):
            x, y, _ = _factori(e)
            f, b = (x, y) if x in (5, 15, 25, 35, 45) else (y, x)
            self.assertIn(f, (5, 15, 25, 35, 45), e)
            self.assertTrue(12 <= b <= 48 and b % 2 == 0 and b % 10, e)
            self.assertEqual(_valoare(e["raspuns"]), f * b, e)
            self.assertEqual(_pereche(e["raspuns"]), (2 * f, b // 2), e)

    def test_mediu_125_si_25(self):
        familii = set()
        for e in genereaza("2.15", "mediu", 30, seed=3):
            x, y, _ = _factori(e)
            f, b = (x, y) if x in (25, 125) else (y, x)
            familii.add(f)
            if f == 125:
                self.assertTrue(b % 8 == 0 and 8 <= b <= 152 and b % 10, e)
                self.assertEqual(_pereche(e["raspuns"]), (1000, b // 8), e)
            else:
                self.assertEqual(f, 25, e)
                self.assertTrue(b % 4 == 0 and 12 <= b <= 96 and b % 10, e)
                self.assertEqual(_pereche(e["raspuns"]), (100, b // 4), e)
            self.assertEqual(_valoare(e["raspuns"]), f * b, e)
        self.assertEqual(familii, {25, 125})

    def test_greu_perechi_ascunse_fara_virgula(self):
        familii = set()
        for e in genereaza("2.15", "greu", 30, seed=3):
            self.assertNotIn(",", e["enunt"] + e["raspuns"], e)
            x, y, _ = _factori(e)
            f, b = (x, y) if x in (75, 175, 225, 375, 625, 875) else (y, x)
            familii.add(f)
            self.assertTrue(b % 10, e)
            if f in (375, 625, 875):
                self.assertTrue(b % 8 == 0 and 8 <= b <= 96, e)
                self.assertEqual(_pereche(e["raspuns"]), (8 * f, b // 8), e)
            else:
                self.assertIn(f, (75, 175, 225), e)
                self.assertTrue(b % 4 == 0 and 12 <= b <= 96, e)
                self.assertEqual(_pereche(e["raspuns"]), (4 * f, b // 4), e)
            self.assertEqual(_valoare(e["raspuns"]), f * b, e)
        self.assertIn(75, familii)
        self.assertTrue(familii & {175, 225} and familii & {375, 625, 875})

    def test_oral_5_ori_par(self):
        for e in genereaza("2.15", "oral", 15, seed=3):
            x, y, _ = _factori(e)
            self.assertEqual(x, 5, e)
            self.assertTrue(12 <= y <= 98 and y % 2 == 0 and y % 10, e)
            self.assertEqual(_pereche(e["raspuns"]), (10, y // 2), e)


if __name__ == "__main__":
    unittest.main()
