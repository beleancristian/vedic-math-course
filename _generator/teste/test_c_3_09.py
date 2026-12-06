"""Teste pentru 3.09 - Divizibilitatea prin osculație. Rulare: ``python -X utf8 -m unittest test_c_3_09 -q``."""
import re
import unittest

from generator import genereaza

# Osculatorii, scriși de mână (din fișă), ca testul să nu depindă de funcția din modul.
OSCULATOR = {7: 5, 13: 4, 19: 2, 23: 7, 29: 3, 39: 4, 49: 5, 3: 1, 9: 1, 17: 12, 43: 13,
             59: 6, 69: 7, 79: 8, 89: 9, 99: 10}


def _numere(text):
    return [int(x) for x in re.findall(r"\d+", text)]


class Test_3_09(unittest.TestCase):

    def _verifica_bloc(self, nivel, impartitori, lo, hi, cu_osculator):
        ex = genereaza("3.09", nivel, 30, seed=3)
        da = 0
        vazute = set()
        for e in ex:
            nums = _numere(e["enunt"])
            n, d = nums[0], nums[1]
            vazute.add(d)
            self.assertIn(d, impartitori, e)
            self.assertTrue(lo <= n <= hi and n % 10 != 0, e)
            p = OSCULATOR[d]
            if cu_osculator:
                self.assertEqual(nums[2], p, e)
            else:
                self.assertEqual(len(nums), 2, e)
            divizibil = n % d == 0
            self.assertTrue(e["raspuns"].startswith("da: " if divizibil else "nu: "), e)
            da += divizibil
            # Lanțul: fiecare pas taie ultima cifră și o adaugă înmulțită cu osculatorul; se oprește sub 100.
            pasi = [int(x) for x in e["raspuns"].split(": ", 1)[1].split(" → ")]
            self.assertEqual(pasi[0], n, e)
            for a, b in zip(pasi, pasi[1:]):
                self.assertGreaterEqual(a, 100, e)
                self.assertEqual(b, a // 10 + p * (a % 10), e)
            self.assertLess(pasi[-1], 100, e)
            self.assertEqual(pasi[-1] % d == 0, divizibil, e)
        self.assertEqual(da, 15, nivel)
        self.assertEqual(vazute, set(impartitori), nivel)
        # Fără alternanța da-nu-da-nu în blocul de 10 al fișei.
        primele = [e["raspuns"][:2] for e in genereaza("3.09", nivel, 10, seed=309)]
        self.assertNotEqual(primele, ["da", "nu"] * 5)

    def test_usor_19_cu_osculatorul_dat(self):
        self._verifica_bloc("usor", (19,), 100, 9999, True)

    def test_mediu_7_13_29_cu_osculatorul_dat(self):
        self._verifica_bloc("mediu", (7, 13, 29), 100, 9999, True)

    def test_greu_23_39_49_fara_osculator(self):
        self._verifica_bloc("greu", (23, 39, 49), 1000, 99999, False)

    def test_oral_osculatorul(self):
        for e in genereaza("3.09", "oral", 15, seed=3):
            d = _numere(e["enunt"])[0]
            p = _numere(e["raspuns"])[0]
            self.assertEqual(p, OSCULATOR[d], e)
            self.assertEqual((10 * p - 1) % d, 0, e)


if __name__ == "__main__":
    unittest.main()
