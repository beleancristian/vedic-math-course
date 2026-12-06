"""Teste pentru 4.03 - Zecimalele periodice. Rulare: ``python -X utf8 -m unittest test_c_4_03 -q``."""
import re
import unittest
from fractions import Fraction

from generator import genereaza


def _fractie(e):
    k, d = (int(x) for x in re.search(r"(\d+)/(\d+)", e["enunt"]).groups())
    return k, d


def _valoare_periodica(text):
    """Valoarea exactă a unui text de forma "3,(285714)" (fără preperioadă), ca Fraction."""
    m = re.fullmatch(r"(\d+),\((\d+)\)", text)
    intreg, per = m.groups()
    return int(intreg) + Fraction(int(per), 10 ** len(per) - 1)


def _perioada_minima(per):
    """Adevărat dacă perioada nu e o repetare a unei perioade mai scurte (0,(33) ar trebui scris 0,(3))."""
    return all(per != per[:j] * (len(per) // j) for j in range(1, len(per)) if len(per) % j == 0)


class Test_4_03(unittest.TestCase):
    """Zecimalele periodice: observare (9, 11, 99), ciclul lui 7, Ekādhika pentru 19 și 29."""

    def _verifica_perioada(self, e):
        k, d = _fractie(e)
        self.assertEqual(_valoare_periodica(e["raspuns"]), Fraction(k, d), e)
        per = re.search(r"\((\d+)\)", e["raspuns"]).group(1)
        self.assertTrue(_perioada_minima(per), e)
        return k, d, per

    def test_usor_numitori_9_3_11_99(self):
        familii = set()
        for e in genereaza("4.03", "usor", 30, seed=3):
            k, d, per = self._verifica_perioada(e)
            self.assertIn(d, (3, 9, 11, 99), e)
            self.assertTrue(1 <= k < d, e)
            if d == 99:
                familii.add("99")
                self.assertNotEqual(k % 11, 0, e)
                self.assertEqual(per, f"{k:02d}", e)
            else:
                familii.add("9 și 11")
            if d == 11:
                self.assertEqual(per, f"{9 * k:02d}", e)
        self.assertEqual(familii, {"99", "9 și 11"})

    def test_mediu_ciclul_lui_7(self):
        cicluri, cu_intregi, fara_intregi = set(), 0, 0
        for e in genereaza("4.03", "mediu", 30, seed=3):
            k, d, per = self._verifica_perioada(e)
            self.assertEqual(d, 7, e)
            self.assertTrue(1 <= k <= 48 and k % 7, e)
            # perioada e mereu o rotire a lui 142857
            self.assertIn(per, "142857142857", e)
            self.assertEqual(len(per), 6, e)
            cicluri.add(per)
            if k < 7:
                fara_intregi += 1
            else:
                cu_intregi += 1
        self.assertEqual(len(cicluri), 6)
        self.assertGreaterEqual(fara_intregi, 6)
        self.assertGreater(cu_intregi, 10)

    def test_greu_primele_sase_zecimale_19_si_29(self):
        numitori = set()
        for e in genereaza("4.03", "greu", 30, seed=3):
            k, d = _fractie(e)
            self.assertIn(d, (19, 29), e)
            self.assertTrue(1 <= k < d, e)
            self.assertIn(f"cheie ({(d + 1) // 10})", e["enunt"], e)
            self.assertEqual(e["raspuns"], str(k * 10 ** 6 // d).zfill(6), e)
            numitori.add(d)
        self.assertEqual(numitori, {19, 29})

    def test_oral_numitor_9(self):
        mici = 0
        for e in genereaza("4.03", "oral", 15, seed=3):
            k, d, per = self._verifica_perioada(e)
            self.assertEqual(d, 9, e)
            self.assertTrue(1 <= k <= 35 and k % 9, e)
            self.assertEqual(per, str(k % 9), e)
            mici += k < 9
        self.assertGreater(mici, 3)


if __name__ == "__main__":
    unittest.main()
