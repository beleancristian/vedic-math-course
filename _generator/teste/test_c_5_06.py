"""Teste pentru 5.06 - Sisteme de două ecuații. Rulare: ``python -X utf8 -m unittest test_c_5_06 -q``.

Verificarea e independentă de generator: coeficienții se citesc din textul enunțului,
soluția din răspuns se înlocuiește în ambele ecuații, iar unicitatea se verifică prin determinant.
"""
import re
import unittest

from generator import genereaza

ECUATIE = re.compile(r"(−?\d*)x ([+−]) (\d*)y = (−?\d+)")


def _int(s):
    return int(s.replace("−", "-"))


def _coef(s):
    """Coeficientul din fața lui x: "" -> 1, "−" -> −1, "−3" -> −3."""
    return {"": 1, "−": -1}.get(s, None) or _int(s)


def citeste(e):
    """((a, b, c), (d, e, f), x, y) din enunț și răspuns."""
    parti = e["enunt"].split(" și ")
    assert len(parti) == 2, e
    ec = []
    for p in parti:
        m = ECUATIE.fullmatch(p)
        assert m, (p, e)
        a = _coef(m.group(1))
        b = (int(m.group(3)) if m.group(3) else 1) * (-1 if m.group(2) == "−" else 1)
        ec.append((a, b, _int(m.group(4))))
    r = re.match(r"x = (−?\d+); y = (−?\d+)", e["raspuns"])
    assert r, e
    return ec[0], ec[1], _int(r.group(1)), _int(r.group(2))


class Test_5_06(unittest.TestCase):
    """Sisteme de două ecuații."""

    def test_toate_nivelurile_se_verifica_prin_inlocuire_si_au_solutie_unica(self):
        for nivel, n in (("usor", 30), ("mediu", 30), ("greu", 30), ("oral", 15)):
            for e in genereaza("5.06", nivel, n, seed=5):
                (a, b, c), (d, ee, f), x, y = citeste(e)
                self.assertEqual(a * x + b * y, c, e)
                self.assertEqual(d * x + ee * y, f, e)
                self.assertNotEqual(a * ee - b * d, 0, e)

    def test_usor_si_oral_suma_si_diferenta(self):
        for nivel, n, hi in (("usor", 30, 20), ("oral", 15, 12)):
            for e in genereaza("5.06", nivel, n, seed=5):
                (a, b, _), (d, ee, _), x, y = citeste(e)
                self.assertEqual((a, b, d, ee), (1, 1, 1, -1), e)
                self.assertTrue(hi >= x > y >= 1, e)

    def test_mediu_general_mic_si_coeficienti_schimbati(self):
        familii = set()
        for e in genereaza("5.06", "mediu", 30, seed=5):
            (a, b, _), (d, ee, _), x, y = citeste(e)
            self.assertTrue(1 <= x <= 9 and 1 <= y <= 9, e)
            if a == ee and b == d:
                familii.add("schimbati")
                self.assertTrue(a != b and 2 <= a <= 9 and 2 <= b <= 9 and x != y, e)
            else:
                familii.add("general")
                self.assertTrue(all(1 <= v <= 5 for v in (a, b, d, ee)), e)
                self.assertNotEqual((a, b, d, ee), (1, 1, 1, -1), e)
        self.assertEqual(familii, {"general", "schimbati"})

    def test_greu_negative_raport_si_schimbati_mari(self):
        familii = set()
        for e in genereaza("5.06", "greu", 30, seed=5):
            (a, b, c), (d, ee, f), x, y = citeste(e)
            if a == ee and b == d and a > 10:
                familii.add("schimbati")
                self.assertTrue(11 <= min(a, b) and max(a, b) <= 49 and a != b, e)
            elif x == 0 or y == 0:
                familii.add("raport")
                # coeficienții necunoscutei nenule sunt în același raport ca termenii liberi
                p, q = (b, ee) if x == 0 else (a, d)
                self.assertEqual(p * f, q * c, e)
            else:
                familii.add("general")
                self.assertTrue(all(1 <= abs(v) <= 6 for v in (a, b, d, ee)), e)
                self.assertLess(min(a, b, d, ee, x, y), 0, e)
        self.assertEqual(familii, {"general", "raport", "schimbati"})

    def test_regula_incrucisata_din_fisa(self):
        """2x + 3y = 8 și 4x + 5y = 14: x = (3 × 14 − 5 × 8) ÷ (3 × 4 − 2 × 5) = 1; y = (8 × 4 − 14 × 2) ÷ 2 = 2."""
        a, b, c, d, ee, f = 2, 3, 8, 4, 5, 14
        numitor = b * d - a * ee
        self.assertEqual((b * f - c * ee) / numitor, 1)
        self.assertEqual((c * d - a * f) / numitor, 2)


if __name__ == "__main__":
    unittest.main()
