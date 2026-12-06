"""Teste pentru 1.07 (calculul de la stânga la dreapta). Rulare: ``python -X utf8 -m unittest test_c_1_07 -q``."""
import re
import unittest

from generator import genereaza


def _operatie(e):
    m = re.fullmatch(r"(\d+) ([+−]) (\d+)", e["enunt"])
    return int(m.group(1)), m.group(2), int(m.group(3))


def _cifre(n):
    return [int(c) for c in str(n).zfill(3)]


def _transporturi(a, b):
    n, t = 0, 0
    for p, q in zip(_cifre(a)[::-1], _cifre(b)[::-1]):
        t = int(p + q + t >= 10)
        n += t
    return n


def _imprumuturi(a, b):
    n, t = 0, 0
    for p, q in zip(_cifre(a)[::-1], _cifre(b)[::-1]):
        t = int(p - q - t < 0)
        n += t
    return n


class Test_1_07(unittest.TestCase):
    """De la stânga la dreapta."""

    def test_usor_doua_cifre_intai_fara_apoi_cu_transport(self):
        cu, fara = 0, 0
        for i, e in enumerate(genereaza("1.07", "usor", 30, seed=3)):
            a, op, b = _operatie(e)
            self.assertTrue(op == "+" and 11 <= a <= 89 and 11 <= b <= 89 and a % 10 and b % 10, e)
            self.assertLess(a + b, 100, e)
            self.assertEqual(int(e["raspuns"]), a + b, e)
            if a % 10 + b % 10 >= 10:
                cu += 1
            else:
                fara += 1
        self.assertEqual((cu, fara), (15, 15))

    def test_mediu_trei_cifre_cu_cel_putin_un_transport(self):
        for e in genereaza("1.07", "mediu", 30, seed=3):
            a, op, b = _operatie(e)
            self.assertTrue(op == "+" and 101 <= a <= 899 and 101 <= b <= 899 and a % 10 and b % 10, e)
            self.assertGreaterEqual(_transporturi(a, b), 1, e)
            self.assertEqual(int(e["raspuns"]), a + b, e)

    def test_greu_scadere_cu_imprumut_si_zeci_diferite(self):
        for e in genereaza("1.07", "greu", 30, seed=3):
            a, op, b = _operatie(e)
            self.assertTrue(op == "−" and 201 <= a <= 999 and 101 <= b <= 899 and a % 10 and b % 10, e)
            self.assertGreaterEqual(a - b, 100, e)
            self.assertGreaterEqual(_imprumuturi(a, b), 1, e)
            self.assertNotEqual(_cifre(a)[1], _cifre(b)[1], e)
            self.assertEqual(int(e["raspuns"]), a - b, e)

    def test_oral_doua_cifre_cu_transport(self):
        for e in genereaza("1.07", "oral", 15, seed=3):
            a, op, b = _operatie(e)
            self.assertTrue(op == "+" and a % 10 + b % 10 >= 10 and a % 10 and b % 10, e)
            self.assertEqual(int(e["raspuns"]), a + b, e)


if __name__ == "__main__":
    unittest.main()
