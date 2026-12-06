"""Teste pentru 4.09 (rădăcina pătrată a pătratelor perfecte). Rulare: ``python -X utf8 -m unittest test_c_4_09 -q``."""
import math
import re
import unittest

from generator import genereaza


def _radicand(e):
    m = re.fullmatch(r"√(\d+)", e["enunt"])
    return int(m.group(1)) if m else None


class Test_4_09(unittest.TestCase):
    """Rădăcina pătrată a pătratelor perfecte."""

    def _verifica(self, nivel, n, lo, hi):
        for e in genereaza("4.09", nivel, n, seed=3):
            N = _radicand(e)
            self.assertIsNotNone(N, e)
            r = math.isqrt(N)
            self.assertEqual(r * r, N, e)
            self.assertEqual(int(e["raspuns"]), r, e)
            self.assertTrue(lo <= r <= hi and r % 10 != 0, e)

    def test_usor_radacini_11_49(self):
        self._verifica("usor", 30, 11, 49)

    def test_mediu_radacini_51_99(self):
        self._verifica("mediu", 30, 51, 99)

    def test_greu_patrate_de_cinci_cifre(self):
        self._verifica("greu", 30, 101, 316)
        for e in genereaza("4.09", "greu", 30, seed=3):
            self.assertEqual(len(str(_radicand(e))), 5, e)

    def test_nivelurile_au_ambele_cifre_posibile(self):
        """Blocul trebuie să antreneze alegerea: apar și cifra mică (1..4) și cifra mare (6..9)."""
        for nivel in ("usor", "mediu", "greu"):
            ultime = {int(e["raspuns"]) % 10 for e in genereaza("4.09", nivel, 30, seed=3)}
            self.assertTrue(ultime & {1, 2, 3, 4} and ultime & {6, 7, 8, 9}, (nivel, ultime))

    def test_oral_patrate_mici_si_zeci_rotunde(self):
        familii = set()
        for e in genereaza("4.09", "oral", 15, seed=3):
            N = _radicand(e)
            r = math.isqrt(N)
            self.assertEqual(r * r, N, e)
            self.assertEqual(int(e["raspuns"]), r, e)
            if r <= 12:
                familii.add("mic")
                self.assertGreaterEqual(r, 2, e)
            else:
                familii.add("zeci")
                self.assertTrue(r % 10 == 0 and 20 <= r <= 90, e)
        self.assertEqual(familii, {"mic", "zeci"})


if __name__ == "__main__":
    unittest.main()
