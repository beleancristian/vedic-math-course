"""Teste pentru 3.11 - Primul cu primul și ultimul cu ultimul. Rulare: ``python -X utf8 -m unittest test_c_3_11 -q``."""
import re
import unittest

from generator import genereaza


def _numere(text):
    return [int(x) for x in re.findall(r"\d+", text)]


def _posibile(D, d):
    """Cifrele care pot fi ultima cifră a câtului exact D ÷ d, după ultimul cu ultimul."""
    return [u for u in range(10) if (d * u) % 10 == D % 10]


class Test_3_11(unittest.TestCase):

    def test_usor_prima_cifra_si_numarul_de_cifre(self):
        cifre_cat, prime = [], []
        for e in genereaza("3.11", "usor", 30, seed=3):
            D, d = _numere(e["enunt"])[:2]
            self.assertTrue(100 <= D <= 9999 and 2 <= d <= 9, e)
            q = D // d
            nums = _numere(e["raspuns"])
            self.assertEqual(nums[0], int(str(q)[0]), e)
            self.assertEqual(nums[1], len(str(q)), e)
            self.assertEqual(nums[2], q, e)
            # Regula de pe abac: prima cifră a lui D cel puțin d -> câtul are tot atâtea cifre cât D, altfel una mai puțin.
            self.assertEqual(len(str(q)), len(str(D)) - (int(str(D)[0]) < d), e)
            if int(str(D)[0]) >= d:
                self.assertLessEqual(d, 4, e)
            cifre_cat.append(len(str(q)))
            prime.append(nums[0])
        self.assertEqual(set(cifre_cat), {2, 3, 4})
        # Fără tiparul „prima cifră e mereu 1".
        self.assertLessEqual(max(prime.count(c) for c in set(prime)), 12)

    def test_mediu_ultima_cifra_are_un_singur_raspuns(self):
        for e in genereaza("3.11", "mediu", 30, seed=3):
            D, d = _numere(e["enunt"])[:2]
            self.assertTrue(1000 <= D <= 9999 and 11 <= d <= 99 and d % 10 in (3, 7, 9), e)
            self.assertEqual(D % d, 0, e)
            self.assertNotEqual(D % 10, 0, e)
            q = D // d
            self.assertTrue(10 <= q <= 99, e)
            self.assertEqual(_posibile(D, d), [q % 10], e)
            self.assertEqual(_numere(e["raspuns"])[0], q % 10, e)

    def test_greu_catul_exact_si_familia_para(self):
        pare = 0
        for e in genereaza("3.11", "greu", 30, seed=3):
            D, d = _numere(e["enunt"])[:2]
            self.assertTrue(21 <= d <= 99 and d % 10 not in (0, 5), e)
            self.assertEqual(D % d, 0, e)
            self.assertNotEqual(D % 10, 0, e)
            q = D // d
            self.assertTrue(11 <= q <= 99, e)
            self.assertEqual(int(e["raspuns"]), q, e)
            if d % 2 == 0:
                pare += 1
                # Două cifre posibile, la distanță de 5; le desparte d × (zeci și 5), fără egalitate.
                u1, u2 = _posibile(D, d)
                self.assertEqual(u2 - u1, 5, e)
                self.assertNotEqual(D, d * (q // 10 * 10 + 5), e)
                self.assertEqual(q % 10, u1 if D < d * (q // 10 * 10 + 5) else u2, e)
            else:
                self.assertEqual(_posibile(D, d), [q % 10], e)
        self.assertEqual(pare, 10)

    def test_oral_ultima_cifra(self):
        for e in genereaza("3.11", "oral", 15, seed=3):
            m, t = _numere(e["enunt"])
            self.assertIn(m, (3, 7, 9), e)
            self.assertTrue(1 <= t <= 9, e)
            self.assertEqual(m * _numere(e["raspuns"])[0] % 10, t, e)


if __name__ == "__main__":
    unittest.main()
