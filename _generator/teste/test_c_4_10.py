"""Teste pentru 4.10 (cuburi pe bază și rădăcini cubice). Rulare: ``python -X utf8 -m unittest test_c_4_10 -q``."""
import re
import unittest

from generator import genereaza


def _radacina_cubica(N):
    r = round(N ** (1 / 3))
    return r if r ** 3 == N else None


def _clasifica(e):
    """(familia, numărul din enunț)."""
    t = e["enunt"]
    m = re.fullmatch(r"(\d+)³", t)
    if m:
        return "cub", int(m.group(1))
    m = re.fullmatch(r"∛(\d+)", t)
    if m:
        return "radical", int(m.group(1))
    m = re.fullmatch(r"Cu ce cifră se termină (\d+)³\?", t)
    if m:
        return "ultima", int(m.group(1))
    m = re.fullmatch(r"Un cub se termină în (\d)\. În ce cifră se termină rădăcina lui cubică\?", t)
    if m:
        return "invers", int(m.group(1))
    return None, None


class Test_4_10(unittest.TestCase):
    """Cuburile numerelor apropiate de bază și rădăcina cubică."""

    def test_usor_cele_trei_familii(self):
        tabel = set(range(2, 10)) | set(range(10, 100, 10))
        familii = set()
        for e in genereaza("4.10", "usor", 30, seed=3):
            f, n = _clasifica(e)
            familii.add(f)
            if f == "cub":
                self.assertIn(n, tabel, e)
                self.assertEqual(int(e["raspuns"]), n ** 3, e)
            elif f == "radical":
                r = _radacina_cubica(n)
                self.assertIn(r, tabel, e)
                self.assertEqual(int(e["raspuns"]), r, e)
            else:
                self.assertEqual(f, "ultima", e)
                self.assertTrue(11 <= n <= 99 and n % 10, e)
                self.assertEqual(int(e["raspuns"]), n ** 3 % 10, e)
        self.assertEqual(familii, {"cub", "radical", "ultima"})

    def _mediu_greu(self, nivel, lo, hi, sub_baza):
        familii = {"cub": 0, "radical": 0}
        for e in genereaza("4.10", nivel, 30, seed=3):
            f, n = _clasifica(e)
            familii[f] += 1
            if f == "radical":
                r = _radacina_cubica(n)
                self.assertIsNotNone(r, e)
                self.assertTrue(lo <= r <= hi and r % 10, e)
                self.assertEqual(int(e["raspuns"]), r, e)
            else:
                self.assertEqual(f, "cub", e)
                baza = 100 if n < 500 else 1000
                d = n - baza
                self.assertTrue((-6 <= d <= -1) if sub_baza else (1 <= d <= 6), e)
                self.assertEqual(int(e["raspuns"]), n ** 3, e)
        self.assertEqual(familii, {"cub": 10, "radical": 20})

    def test_mediu_radacini_11_39_si_cuburi_peste_baza(self):
        self._mediu_greu("mediu", 11, 39, sub_baza=False)

    def test_greu_radacini_41_99_si_cuburi_sub_baza(self):
        self._mediu_greu("greu", 41, 99, sub_baza=True)

    def test_oral_cuburi_mici_si_ultima_cifra_inapoi(self):
        familii = set()
        for e in genereaza("4.10", "oral", 15, seed=3):
            f, n = _clasifica(e)
            familii.add(f)
            if f == "cub":
                self.assertTrue(1 <= n <= 10, e)
                self.assertEqual(int(e["raspuns"]), n ** 3, e)
            else:
                self.assertEqual(f, "invers", e)
                r = int(e["raspuns"])
                self.assertEqual(r ** 3 % 10, n, e)
        self.assertEqual(familii, {"cub", "invers"})


if __name__ == "__main__":
    unittest.main()
