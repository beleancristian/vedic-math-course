"""Teste pentru 4.08 (suma cifrelor unui pătrat și ultima lui cifră). Rulare: ``python -X utf8 -m unittest test_c_4_08 -q``."""
import math
import re
import unittest

from generator import genereaza


def _suma(n):
    return 9 if n % 9 == 0 else n % 9


def _numar(e):
    return int(re.search(r"\d+", e["enunt"]).group(0))


class Test_4_08(unittest.TestCase):
    """Suma cifrelor unui pătrat și ultima lui cifră."""

    def test_usor_ultima_cifra_decide(self):
        raspunsuri = set()
        for e in genereaza("4.08", "usor", 30, seed=3):
            n = _numar(e)
            self.assertTrue(100 <= n <= 9999 and "ultima cifră" in e["enunt"], e)
            if n % 10 in (2, 3, 7, 8):
                self.assertEqual(e["raspuns"], f"nu (se termină în {n % 10})", e)
                self.assertNotEqual(math.isqrt(n) ** 2, n, e)
            else:
                self.assertEqual(e["raspuns"], f"da, poate (se termină în {n % 10})", e)
                self.assertTrue(math.isqrt(n) ** 2 == n or n % 10 in (1, 4, 6, 9), e)
            raspunsuri.add(e["raspuns"][:2])
        self.assertEqual(raspunsuri, {"nu", "da"})

    def test_mediu_suma_cifrelor_decide(self):
        raspunsuri = set()
        for e in genereaza("4.08", "mediu", 30, seed=3):
            n = _numar(e)
            self.assertTrue(1001 <= n <= 99999 and n % 10 in (1, 4, 6, 9), e)
            s = _suma(n)
            if s in (1, 4, 7, 9):
                self.assertEqual(e["raspuns"], f"da, poate (suma cifrelor dă {s})", e)
            else:
                self.assertEqual(e["raspuns"], f"nu (suma cifrelor dă {s})", e)
                self.assertNotEqual(math.isqrt(n) ** 2, n, e)
            raspunsuri.add(e["raspuns"][:2])
        self.assertEqual(raspunsuri, {"nu", "da"})

    def test_greu_trece_ambele_teste_raspuns_verificat_cu_isqrt(self):
        raspunsuri = set()
        for e in genereaza("4.08", "greu", 30, seed=3):
            n = _numar(e)
            self.assertTrue(1000 <= n <= 9999, e)
            self.assertIn(n % 10, (1, 4, 5, 6, 9), e)
            self.assertIn(_suma(n), (1, 4, 7, 9), e)
            k = math.isqrt(n)
            if k * k == n:
                self.assertEqual(e["raspuns"], f"da ({k}² = {n})", e)
            else:
                self.assertNotIn(n % 10, (0, 5), e)
                self.assertEqual(e["raspuns"], f"nu (e între {k}² = {k * k} și {k + 1}² = {(k + 1) ** 2})", e)
            raspunsuri.add(e["raspuns"][:2])
        self.assertEqual(raspunsuri, {"nu", "da"})

    def test_cinci_da_si_cinci_nu_in_fiecare_bloc_de_10(self):
        for nivel in ("usor", "mediu", "greu"):
            ex = genereaza("4.08", nivel, 30, seed=5)
            for k in range(0, 30, 10):
                da = sum(e["raspuns"].startswith("da") for e in ex[k:k + 10])
                self.assertEqual(da, 5, (nivel, k))

    def test_oral_ultima_cifra_a_patratului(self):
        for e in genereaza("4.08", "oral", 15, seed=3):
            n = int(re.fullmatch(r"Ultima cifră a lui (\d+)²", e["enunt"]).group(1))
            self.assertTrue(11 <= n <= 99 and n % 10, e)
            self.assertEqual(e["raspuns"], str(n * n % 10), e)


if __name__ == "__main__":
    unittest.main()
