"""Teste pentru 5.02 - Fracții prin vertical și încrucișat. Rulare: ``python -X utf8 -m unittest test_c_5_02 -q``."""
import re
import unittest
from fractions import Fraction
from math import gcd

from generator import genereaza

FR = r"(\d+)/(\d+)"


def _raspuns_fractie(test, r):
    """„22/15 (1 7/15)" sau „7/10" -> Fraction; verifică și partea cu întregi, dacă există."""
    m = re.fullmatch(rf"{FR}(?: \((\d+) {FR}\))?", r)
    test.assertIsNotNone(m, r)
    f = Fraction(int(m.group(1)), int(m.group(2)))
    test.assertEqual((f.numerator, f.denominator), (int(m.group(1)), int(m.group(2))), f"nesimplificat: {r}")
    if f > 1:
        test.assertIsNotNone(m.group(3), f"lipsesc întregii: {r}")
        test.assertEqual(int(m.group(3)) + Fraction(int(m.group(4)), int(m.group(5))), f, r)
        test.assertLess(int(m.group(4)), int(m.group(5)), r)
    else:
        test.assertIsNone(m.group(3), r)
    return f


def _raspuns_mixt(test, r):
    """„10 2/15" sau „2/15" -> Fraction, cu partea fracționară proprie și ireductibilă."""
    m = re.fullmatch(rf"(?:(\d+) )?{FR}", r)
    test.assertIsNotNone(m, r)
    a, b = int(m.group(2)), int(m.group(3))
    test.assertTrue(0 < a < b and gcd(a, b) == 1, r)
    return int(m.group(1) or 0) + Fraction(a, b)


def _ireductibila_proprie(a, b):
    return 1 <= a < b and gcd(a, b) == 1


class Test_5_02(unittest.TestCase):
    """Răspunsurile se recalculează cu fractions.Fraction."""

    def test_usor_adunare_numitori_primi_intre_ei(self):
        for e in genereaza("5.02", "usor", 30, seed=3):
            m = re.fullmatch(rf"Adună: {FR} \+ {FR}", e["enunt"])
            self.assertIsNotNone(m, e)
            a, b, c, d = map(int, m.groups())
            self.assertTrue(_ireductibila_proprie(a, b) and _ireductibila_proprie(c, d), e)
            self.assertTrue(2 <= b < d <= 9 and gcd(b, d) == 1 and not a == c == 1, e)
            f = _raspuns_fractie(self, e["raspuns"])
            self.assertEqual(f, Fraction(a, b) + Fraction(c, d), e)
            self.assertEqual(f.denominator, b * d, e)  # crucea dă direct numitorul, fără simplificare

    def test_mediu_scadere_si_comparare(self):
        familii = set()
        for e in genereaza("5.02", "mediu", 40, seed=3):
            if m := re.fullmatch(rf"Scade: {FR} − {FR}", e["enunt"]):
                familii.add("scădere")
                a, b, c, d = map(int, m.groups())
                self.assertTrue(_ireductibila_proprie(a, b) and _ireductibila_proprie(c, d), e)
                self.assertTrue(b != d and 2 <= min(b, d) and max(b, d) <= 9 and gcd(b, d) == 1 and not a == c == 1, e)
                f = _raspuns_fractie(self, e["raspuns"])
                self.assertTrue(f > 0 and f == Fraction(a, b) - Fraction(c, d), e)
                continue
            m = re.fullmatch(rf"Care e mai mare: {FR} sau {FR}\?", e["enunt"])
            self.assertIsNotNone(m, e)
            familii.add("comparare")
            a, b, c, d = map(int, m.groups())
            self.assertTrue(_ireductibila_proprie(a, b) and _ireductibila_proprie(c, d), e)
            self.assertTrue(5 <= b < d <= 12 and a != c, e)
            x, y = Fraction(a, b), Fraction(c, d)
            self.assertTrue(x != y and abs(x - y) <= Fraction(1, 10), e)
            mare = f"{a}/{b}" if x > y else f"{c}/{d}"
            self.assertEqual(e["raspuns"], f"{mare} ({a * d} față de {c * b})", e)
        self.assertEqual(familii, {"scădere", "comparare"})

    def test_greu_cele_trei_familii(self):
        familii = set()
        for e in genereaza("5.02", "greu", 45, seed=3):
            if m := re.fullmatch(rf"Simplifică: {FR}", e["enunt"]):
                familii.add("simplificare")
                n, d = map(int, m.groups())
                r = re.fullmatch(FR, e["raspuns"])
                self.assertIsNotNone(r, e)
                p, q = map(int, r.groups())
                self.assertTrue(_ireductibila_proprie(p, q) and 3 <= q <= 12, e)
                self.assertEqual(Fraction(n, d), Fraction(p, q), e)
                self.assertIn(n // p, (4, 6, 8, 9, 12, 14, 15, 16, 18), e)
            elif m := re.fullmatch(rf"(Adună|Scade): {FR} ([+−]) {FR}", e["enunt"]):
                familii.add("divizor comun")
                a, b, c, d = int(m.group(2)), int(m.group(3)), int(m.group(5)), int(m.group(6))
                self.assertTrue(_ireductibila_proprie(a, b) and _ireductibila_proprie(c, d), e)
                self.assertTrue(4 <= b <= 20 and 4 <= d <= 20 and gcd(b, d) >= 2 and b % d and d % b, e)
                asteptat = Fraction(a, b) + Fraction(c, d) if m.group(4) == "+" else Fraction(a, b) - Fraction(c, d)
                self.assertEqual(m.group(1), "Adună" if m.group(4) == "+" else "Scade", e)
                f = _raspuns_fractie(self, e["raspuns"])
                self.assertTrue(f > 0 and f == asteptat, e)
            else:
                m = re.fullmatch(rf"(Adună|Scade): (\d+) {FR} ([+−]) (\d+) {FR}", e["enunt"])
                self.assertIsNotNone(m, e)
                familii.add("întregi")
                mi, a, b, semn, ni, c, d = (m.group(k) for k in range(2, 9))
                mi, a, b, ni, c, d = map(int, (mi, a, b, ni, c, d))
                self.assertTrue(1 <= mi <= 9 and 1 <= ni <= 9 and gcd(b, d) == 1 and b != d and max(b, d) <= 9, e)
                self.assertTrue(_ireductibila_proprie(a, b) and _ireductibila_proprie(c, d), e)
                x, y = mi + Fraction(a, b), ni + Fraction(c, d)
                asteptat = x + y if semn == "+" else x - y
                f = _raspuns_mixt(self, e["raspuns"])
                self.assertTrue(f > 0 and f == asteptat, e)
        self.assertEqual(familii, {"simplificare", "divizor comun", "întregi"})

    def test_oral_fractii_cu_unu_sus(self):
        for e in genereaza("5.02", "oral", 15, seed=3):
            m = re.fullmatch(r"Cât fac 1/(\d+) ([+−]) 1/(\d+)\?", e["enunt"])
            self.assertIsNotNone(m, e)
            b, d = int(m.group(1)), int(m.group(3))
            self.assertTrue(2 <= b < d <= 9 and gcd(b, d) == 1, e)
            asteptat = Fraction(1, b) + Fraction(1, d) if m.group(2) == "+" else Fraction(1, b) - Fraction(1, d)
            self.assertEqual(_raspuns_fractie(self, e["raspuns"]), asteptat, e)

    def test_adunarile_nu_se_repeta_inversate(self):
        for nivel in ("usor", "oral"):
            vazute = set()
            for e in genereaza("5.02", nivel, 15 if nivel == "oral" else 30, seed=4):
                fr = tuple(sorted(re.findall(FR, e["enunt"])))
                cheie = (fr, "+" in e["enunt"])
                self.assertNotIn(cheie, vazute, e)
                vazute.add(cheie)


if __name__ == "__main__":
    unittest.main()
