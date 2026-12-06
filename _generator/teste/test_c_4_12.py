"""Teste pentru 4.12 - Restul zecimal în împărțirea directă. Rulare: ``python -X utf8 -m unittest test_c_4_12 -q``."""
import random
import re
import unittest
from fractions import Fraction

from generator import genereaza
from concepte.c_4_12 import pasii_impartirii_directe


def _date(e):
    m = re.fullmatch(r"(Până la prima zecimală|Până la a doua zecimală|Rotunjit la trei zecimale): (\d+) ÷ (\d+)",
                     e["enunt"])
    tip, N, d = m.group(1), int(m.group(2)), int(m.group(3))
    intreg, zec = re.fullmatch(r"(\d+),(\d+)", e["raspuns"]).groups()
    return tip, N, d, intreg, zec


def _jos(N, d, k):
    return N * 10 ** k // d


def _rotunjit(N, d, k):
    """Rotunjire calculată altfel decât în generator: din a (k+1)-a zecimală."""
    v = N * 10 ** (k + 1) // d
    return v // 10 + (1 if v % 10 >= 5 else 0)


class Test_4_12(unittest.TestCase):
    """Împărțirea directă continuată după virgulă."""

    def test_pasii_dau_catul_si_restul_adevarate(self):
        rng = random.Random(5)
        for _ in range(3000):
            d = rng.randint(21, 99)
            if d % 10 == 0:
                continue
            N, k = rng.randint(10, 99999), rng.randint(0, 4)
            if N * 10 ** k < 10 * d:
                continue
            cifre, intregi, pasi = pasii_impartirii_directe(N, d, k)
            self.assertEqual(int("".join(map(str, cifre))), N * 10 ** k // d, (N, d, k))
            self.assertEqual(pasi[-1]["urm"], N * 10 ** k % d, (N, d, k))
            self.assertTrue(all(0 <= c <= 9 for c in cifre), (N, d, k))
            self.assertEqual(len(cifre) - intregi, k, (N, d, k))
        # exemplul din fișă: 4321 ÷ 73 cu trei zecimale, 59,191
        cifre, intregi, pasi = pasii_impartirii_directe(4321, 73, 3)
        self.assertEqual((cifre, intregi), ([5, 9, 1, 9, 1], 2))
        self.assertEqual([p["micsorari"] for p in pasi], [1, 0, 1, 0, 0])

    def test_usor_fara_micsorari(self):
        for e in genereaza("4.12", "usor", 30, seed=3):
            tip, N, d, intreg, zec = _date(e)
            self.assertEqual(tip, "Până la prima zecimală", e)
            self.assertTrue(100 <= N <= 999 and N >= d and 2 <= d // 10 <= 9 and 1 <= d % 10 <= 3, e)
            self.assertEqual(int(intreg + zec), _jos(N, d, 1), e)
            self.assertEqual(len(zec), 1, e)
            self.assertNotEqual(zec, "0", e)
            self.assertNotEqual(N % d, 0, e)
            _, _, pasi = pasii_impartirii_directe(N, d, 1)
            self.assertTrue(all(p["micsorari"] == 0 and not p["cap"] for p in pasi), e)

    def test_mediu_doua_zecimale(self):
        cu_micsorari = 0
        for e in genereaza("4.12", "mediu", 30, seed=3):
            tip, N, d, intreg, zec = _date(e)
            self.assertEqual(tip, "Până la a doua zecimală", e)
            self.assertTrue(1000 <= N <= 9999 and 3 <= d // 10 <= 9 and d % 10, e)
            self.assertEqual(int(intreg + zec), _jos(N, d, 2), e)
            self.assertEqual(len(zec), 2, e)
            self.assertNotEqual((N * 10) % d, 0, e)
            _, _, pasi = pasii_impartirii_directe(N, d, 2)
            self.assertFalse(any(p["cap"] for p in pasi), e)
            cu_micsorari += any(p["micsorari"] for p in pasi)
        self.assertGreater(cu_micsorari, 5)

    def test_greu_rotunjire_la_trei_zecimale(self):
        familii, in_sus, in_jos = set(), 0, 0
        for e in genereaza("4.12", "greu", 30, seed=3):
            tip, N, d, intreg, zec = _date(e)
            self.assertEqual(tip, "Rotunjit la trei zecimale", e)
            self.assertTrue(21 <= d <= 98 and d % 10, e)
            self.assertEqual(len(zec), 3, e)
            self.assertEqual(int(intreg + zec), _rotunjit(N, d, 3), e)
            self.assertNotEqual((N * 1000) % d, 0, e)
            if N < d:
                familii.add("sub 1")
                self.assertEqual(intreg, "0", e)
            else:
                familii.add("patru cifre")
                self.assertTrue(1000 <= N <= 9999, e)
            if _rotunjit(N, d, 3) > _jos(N, d, 3):
                in_sus += 1
            else:
                in_jos += 1
        self.assertEqual(familii, {"sub 1", "patru cifre"})
        self.assertGreater(in_sus, 5)
        self.assertGreater(in_jos, 5)

    def test_oral_fractii_care_se_termina(self):
        for e in genereaza("4.12", "oral", 15, seed=3):
            k, d = (int(x) for x in re.search(r"(\d+)/(\d+)", e["enunt"]).groups())
            self.assertIn(d, (2, 4, 5, 8, 20, 25), e)
            self.assertTrue(1 <= k < d, e)
            self.assertEqual(Fraction(e["raspuns"].replace(",", ".")), Fraction(k, d), e)


if __name__ == "__main__":
    unittest.main()
