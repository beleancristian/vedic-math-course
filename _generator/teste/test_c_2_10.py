"""Teste pentru 2.10 (vertical și încrucișat la trei cifre). Rulare: ``python -X utf8 -m unittest test_c_2_10 -q``."""
import re
import unittest

from generator import genereaza


def _numere(e):
    return [int(x) for x in re.findall(r"\d+", e["enunt"])]


def _bucati(x, y):
    """Recalculat independent: suma produselor de cifre pe fiecare poziție, de la stânga."""
    a, b = str(x), str(y)
    out = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            out[i + j] += int(a[i]) * int(b[j])
    return out


def _din_bucati(bucati):
    """„Ce am, ori 10, plus bucata nouă"."""
    r = 0
    for p in bucati:
        r = r * 10 + p
    return r


class Test_2_10(unittest.TestCase):

    def _verifica_comun(self, e):
        x, y = _numere(e)
        self.assertEqual(int(e["raspuns"]), x * y, e)
        self.assertEqual(_din_bucati(_bucati(x, y)), x * y, e)
        self.assertNotIn("0", f"{x}{y}", e)
        self.assertNotIn(111, (x, y), e)
        return x, y

    def test_usor_abc_ori_1d_fara_transport(self):
        for e in genereaza("2.10", "usor", 30, seed=3):
            x, y = self._verifica_comun(e)
            self.assertTrue(111 <= x <= 444 and max(int(c) for c in str(x)) <= 4, e)
            self.assertIn(y, (12, 13, 14), e)
            self.assertLessEqual(max(_bucati(x, y)), 9, e)

    def test_mediu_trei_cifre_ori_doua_in_ambele_ordini_cu_transport(self):
        ordini = set()
        for e in genereaza("2.10", "mediu", 30, seed=3):
            x, y = self._verifica_comun(e)
            ordini.add("3x2" if x >= 100 else "2x3")
            lung, scurt = max(x, y), min(x, y)
            self.assertTrue(100 <= lung <= 999 and 10 <= scurt <= 99 and scurt != 11, e)
            self.assertGreaterEqual(max(_bucati(lung, scurt)[1:]), 10, e)
        self.assertEqual(ordini, {"3x2", "2x3"})

    def test_greu_trei_cifre_ori_trei_cifre(self):
        for e in genereaza("2.10", "greu", 30, seed=3):
            x, y = self._verifica_comun(e)
            self.assertTrue(100 <= x <= 999 and 100 <= y <= 999, e)
            self.assertEqual(len(_bucati(x, y)), 5, e)
            self.assertFalse(x >= 991 and y >= 991, e)

    def test_oral_abc_ori_12_fara_transport(self):
        for e in genereaza("2.10", "oral", 15, seed=3):
            x, y = self._verifica_comun(e)
            self.assertEqual(y, 12, e)
            self.assertLessEqual(max(_bucati(x, y)), 9, e)

    def test_exemplele_din_fisa(self):
        self.assertEqual(_bucati(123, 12), [1, 4, 7, 6])
        self.assertEqual(_bucati(234, 321), [6, 13, 20, 11, 4])
        self.assertEqual(_din_bucati(_bucati(3142, 23)), 72266)


if __name__ == "__main__":
    unittest.main()
