"""Teste pentru 2.03 - Înmulțirea cu 9, 99, 999 și cu numere terminate în 9."""
import re
import unittest

from generator import genereaza


def _factori(e):
    return tuple(int(x) for x in re.fullmatch(r"(\d+) × (\d+)", e["enunt"]).groups())


def _nikhilam(a, nouari):
    """Metoda fișei: (a − 1) urmat de complementul lui a față de 10^nouari, scris pe `nouari` cifre."""
    return int(f"{a - 1}{10 ** nouari - a:0{nouari}d}")


class Test_2_03(unittest.TestCase):

    def test_usor_doua_cifre_ori_9(self):
        for e in genereaza("2.03", "usor", 30, seed=3):
            a, m = _factori(e)
            self.assertEqual(m, 9, e)
            self.assertTrue(11 <= a <= 99 and a % 10, e)
            self.assertEqual(int(e["raspuns"]), a * 10 - a, e)

    def test_mediu_si_oral_ori_99_cu_regula(self):
        for nivel, lo, hi, n in (("mediu", 11, 99, 30), ("oral", 71, 98, 15)):
            for e in genereaza("2.03", nivel, n, seed=3):
                a, m = _factori(e)
                self.assertEqual(m, 99, e)
                self.assertTrue(lo <= a <= hi and a % 10, e)
                self.assertEqual(int(e["raspuns"]), _nikhilam(a, 2), e)

    def test_greu_cele_trei_familii(self):
        familii = set()
        for e in genereaza("2.03", "greu", 60, seed=3):
            a, m = _factori(e)
            self.assertNotEqual(a % 10, 0, e)
            if m == 999 and a >= 100:
                familii.add("trei nouari")
                self.assertTrue(a <= 999, e)
                self.assertEqual(int(e["raspuns"]), _nikhilam(a, 3), e)
            elif m in (99, 999):
                familii.add("cifre mai putine")
                self.assertTrue((m == 99 and 2 <= a <= 9) or (m == 999 and 11 <= a <= 99), e)
                self.assertEqual(int(e["raspuns"]), _nikhilam(a, len(str(m))), e)
            else:
                familii.add("terminat in 9")
                self.assertIn(m, (19, 29, 39, 49), e)
                self.assertTrue(12 <= a <= 59, e)
                self.assertEqual(int(e["raspuns"]), a * (m + 1) - a, e)
        self.assertEqual(familii, {"trei nouari", "cifre mai putine", "terminat in 9"})


if __name__ == "__main__":
    unittest.main()
