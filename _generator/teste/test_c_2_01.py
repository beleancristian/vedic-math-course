"""Teste pentru 2.01 - Înmulțirea cu 4, 8, 5, 25, 50."""
import re
import unittest

from generator import genereaza


def _factori(e):
    a, m = (int(x) for x in re.fullmatch(r"(\d+) × (\d+)", e["enunt"]).groups())
    return a, m


class Test_2_01(unittest.TestCase):

    def _verifica(self, e, a, m):
        self.assertEqual(int(e["raspuns"]), a * m, e)
        self.assertNotEqual(a % 10, 0, e)

    def test_usor_ori_5(self):
        for e in genereaza("2.01", "usor", 30, seed=3):
            a, m = _factori(e)
            self.assertEqual(m, 5, e)
            self.assertTrue(12 <= a <= 98, e)
            self._verifica(e, a, m)

    def test_mediu_ori_25_cu_par_si_ori_50(self):
        vazute = set()
        for e in genereaza("2.01", "mediu", 30, seed=3):
            a, m = _factori(e)
            vazute.add(m)
            if m == 25:
                self.assertTrue(12 <= a <= 96 and a % 2 == 0, e)
            else:
                self.assertEqual(m, 50, e)
                self.assertTrue(12 <= a <= 98, e)
            self._verifica(e, a, m)
        self.assertEqual(vazute, {25, 50})

    def test_greu_cele_trei_familii(self):
        vazute = set()
        for e in genereaza("2.01", "greu", 30, seed=3):
            a, m = _factori(e)
            vazute.add(m)
            if m in (4, 8):
                self.assertTrue(101 <= a <= 999, e)
            else:
                self.assertEqual(m, 25, e)
                self.assertTrue(13 <= a <= 99 and a % 2 == 1, e)
            self._verifica(e, a, m)
        self.assertEqual(vazute, {4, 8, 25})

    def test_oral_ori_5_mic(self):
        for e in genereaza("2.01", "oral", 15, seed=3):
            a, m = _factori(e)
            self.assertEqual(m, 5, e)
            self.assertTrue(11 <= a <= 29, e)
            self._verifica(e, a, m)


if __name__ == "__main__":
    unittest.main()
