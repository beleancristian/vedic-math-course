"""Teste pentru 2.14 (înmulțirea țărănească rusească). Rulare: ``python -X utf8 -m unittest test_c_2_14 -q``."""
import re
import unittest

from generator import genereaza


def _tabel(a, b):
    """Tabelul scris independent: rândurile (stânga, dreapta) până la 1 în stânga."""
    randuri = []
    while a:
        randuri.append((a, b))
        a, b = a // 2, 2 * b
    return randuri


class Test_2_14(unittest.TestCase):
    """Înmulțirea țărănească rusească."""

    def _verifica(self, e, stanga_ok):
        m = re.fullmatch(r"(\d+) × (\d+)", e["enunt"])
        self.assertIsNotNone(m, e)
        a, b = int(m.group(1)), int(m.group(2))
        self.assertLessEqual(a, b, e)
        self.assertTrue(stanga_ok(a), e)
        self.assertNotIn(a, (1, 2, 4, 8, 16, 32, 64), e)
        self.assertTrue(a % 10 and b % 10, e)
        pastrate = [dr for st, dr in _tabel(a, b) if st % 2]
        self.assertEqual(sum(pastrate), a * b, e)
        self.assertEqual(e["raspuns"], f"{a * b} ({' + '.join(map(str, pastrate))})", e)
        self.assertGreaterEqual(len(pastrate), 2, e)
        return a, b

    def test_usor_stanga_mica(self):
        for e in genereaza("2.14", "usor", 30, seed=3):
            a, b = self._verifica(e, lambda a: a in (3, 5, 6, 7))
            self.assertTrue(11 <= b <= 30, e)

    def test_mediu(self):
        for e in genereaza("2.14", "mediu", 30, seed=3):
            a, b = self._verifica(e, lambda a: 11 <= a <= 25)
            self.assertTrue(11 <= b <= 40, e)

    def test_greu(self):
        for e in genereaza("2.14", "greu", 30, seed=3):
            a, b = self._verifica(e, lambda a: 20 <= a <= 60)
            self.assertTrue(26 <= b <= 99, e)

    def test_oral_dublu_si_jumatate(self):
        tipuri = set()
        for e in genereaza("2.14", "oral", 15, seed=3):
            m = re.fullmatch(r"(Dublul|Jumătatea) lui (\d+)", e["enunt"])
            self.assertIsNotNone(m, e)
            a = int(m.group(2))
            self.assertTrue(a % 10, e)
            tipuri.add(m.group(1))
            if m.group(1) == "Dublul":
                self.assertTrue(13 <= a <= 99 and e["raspuns"] == str(2 * a), e)
            else:
                self.assertTrue(22 <= a <= 198 and a % 2 == 0 and e["raspuns"] == str(a // 2), e)
        self.assertEqual(tipuri, {"Dublul", "Jumătatea"})


if __name__ == "__main__":
    unittest.main()
