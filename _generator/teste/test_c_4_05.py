"""Teste pentru 4.05 (pătratul numerelor apropiate de o bază). Rulare: ``python -X utf8 -m unittest test_c_4_05 -q``."""
import re
import unittest

from generator import genereaza


def _in(n, baza, dmin, dmax):
    return dmin <= abs(n - baza) <= dmax and n % 10 != 0


class Test_4_05(unittest.TestCase):
    """Pătratul numerelor apropiate de o bază."""

    def _verifica(self, e):
        n = int(re.fullmatch(r"(\d+)²", e["enunt"]).group(1))
        self.assertEqual(e["raspuns"], str(n * n), e)
        self.assertNotEqual(n % 10, 0, e)
        return n

    def test_usor_baza_100_si_1000_deficienta_de_o_cifra(self):
        baze = set()
        for e in genereaza("4.05", "usor", 30, seed=3):
            n = self._verifica(e)
            baza = 100 if n < 500 else 1000
            baze.add(baza)
            self.assertTrue(_in(n, baza, 1, 9), e)
        self.assertEqual(baze, {100, 1000})

    def test_mediu_transport_zece_si_mie(self):
        familii = set()
        for e in genereaza("4.05", "mediu", 30, seed=3):
            n = self._verifica(e)
            if n < 20:
                familii.add("zece")
                self.assertTrue(11 <= n <= 19, e)
            elif n < 500:
                familii.add("transport")
                self.assertTrue(_in(n, 100, 11, 15), e)
                self.assertGreaterEqual((n - 100) ** 2, 100, e)
            else:
                familii.add("mie")
                self.assertTrue(_in(n, 1000, 11, 19), e)
        self.assertEqual(familii, {"zece", "transport", "mie"})

    def test_greu_proportional_si_departe_de_baza(self):
        familii = set()
        for e in genereaza("4.05", "greu", 30, seed=3):
            n = self._verifica(e)
            if n < 70:
                familii.add("50")
                self.assertTrue(_in(n, 50, 1, 6), e)
            elif n < 150:
                familii.add("100 departe")
                self.assertTrue(_in(n, 100, 16, 19), e)
            elif n < 400:
                familii.add("200 sau 300")
                self.assertTrue(_in(n, 200, 1, 9) or _in(n, 300, 1, 9), e)
            else:
                familii.add("10000")
                self.assertTrue(_in(n, 10000, 1, 19), e)
        self.assertTrue({"50", "200 sau 300"} <= familii, familii)
        self.assertTrue(familii & {"100 departe", "10000"}, familii)

    def test_oral_baza_100(self):
        for e in genereaza("4.05", "oral", 15, seed=3):
            self.assertTrue(_in(self._verifica(e), 100, 1, 9), e)


if __name__ == "__main__":
    unittest.main()
