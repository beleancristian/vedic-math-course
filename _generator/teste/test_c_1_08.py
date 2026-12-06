"""Teste pentru 1.08 (separarea numerelor). Rulare: ``python -X utf8 -m unittest test_c_1_08 -q``."""
import re
import unittest

from generator import genereaza


def _operatie(e):
    m = re.fullmatch(r"(\d+) ([+−×]) (\d+)", e["enunt"])
    return int(m.group(1)), m.group(2), int(m.group(3))


def _bucati(n):
    return n // 100, n % 100


class Test_1_08(unittest.TestCase):
    """Separarea numerelor: ab | cd."""

    def test_usor_adunare_fara_transport_peste_taietura(self):
        for e in genereaza("1.08", "usor", 30, seed=3):
            x, op, y = _operatie(e)
            self.assertEqual(op, "+", e)
            (ab, cd), (ef, gh) = _bucati(x), _bucati(y)
            self.assertTrue(1000 <= x <= 9999 and 1000 <= y <= 9999 and cd % 10 and gh % 10, e)
            self.assertTrue(ab + ef < 100 and cd + gh < 100, e)
            self.assertTrue(ab % 10 + ef % 10 >= 10 or cd % 10 + gh % 10 >= 10, e)
            self.assertEqual(int(e["raspuns"]), x + y, e)

    def test_mediu_dublu_fara_depasire_si_scadere_fara_imprumut_peste_taietura(self):
        familii = set()
        for e in genereaza("1.08", "mediu", 30, seed=3):
            x, op, y = _operatie(e)
            if op == "×":
                familii.add("dublu")
                self.assertEqual(x, 2, e)
                ab, cd = _bucati(y)
                self.assertTrue(10 <= ab <= 99 and 10 <= cd <= 49 and cd % 10, e)
                self.assertEqual(int(e["raspuns"]), 2 * y, e)
            else:
                familii.add("scadere")
                self.assertEqual(op, "−", e)
                (ab, cd), (ef, gh) = _bucati(x), _bucati(y)
                self.assertTrue(ab > ef >= 10 and cd > gh and cd % 10 and gh % 10, e)
                self.assertTrue(ab % 10 < ef % 10 or cd % 10 < gh % 10, e)
                self.assertEqual(int(e["raspuns"]), x - y, e)
        self.assertEqual(familii, {"dublu", "scadere"})

    def test_greu_depasire_peste_taietura_si_inmultire_cu_3_4_5(self):
        familii = set()
        for e in genereaza("1.08", "greu", 30, seed=3):
            x, op, y = _operatie(e)
            if op == "+":
                familii.add("adunare")
                (ab, cd), (ef, gh) = _bucati(x), _bucati(y)
                self.assertTrue(cd + gh >= 100 and ab + ef + 1 < 100 and cd % 10 and gh % 10, e)
                self.assertEqual(int(e["raspuns"]), x + y, e)
            elif x == 2:
                familii.add("dublu")
                ab, cd = _bucati(y)
                self.assertTrue(10 <= ab <= 99 and 50 <= cd <= 99 and cd % 10, e)
                self.assertEqual(int(e["raspuns"]), 2 * y, e)
            else:
                familii.add("k")
                ab, cd = _bucati(y)
                self.assertTrue(3 <= x <= 5 and 10 <= ab <= 99 and 10 <= cd and x * cd < 100 and cd % 10, e)
                self.assertEqual(int(e["raspuns"]), x * y, e)
        self.assertEqual(familii, {"adunare", "dublu", "k"})

    def test_oral_dublu_de_trei_cifre(self):
        for e in genereaza("1.08", "oral", 15, seed=3):
            x, op, y = _operatie(e)
            self.assertTrue(op == "×" and x == 2 and 110 <= y <= 949 and 10 <= y % 100 <= 49 and y % 10, e)
            self.assertEqual(int(e["raspuns"]), 2 * y, e)


if __name__ == "__main__":
    unittest.main()
