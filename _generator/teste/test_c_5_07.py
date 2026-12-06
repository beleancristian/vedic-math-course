"""Teste pentru 5.07 - Triplete pitagorice. Rulare: ``python -X utf8 -m unittest test_c_5_07 -q``.

Verificarea e independentă de generator: numerele se citesc din enunț și din răspuns,
iar fiecare triplet se verifică direct cu a² + b² = c².
"""
import re
import unittest

from generator import genereaza


def numere(text):
    return [int(x) for x in re.findall(r"\d+", text)]


def e_triplet(a, b, c):
    return a > 0 and b > 0 and a * a + b * b == c * c


def triplet_din(text):
    m = re.search(r"\((\d+), (\d+), (\d+)\)", text)
    return tuple(map(int, m.groups())) if m else None


class Test_5_07(unittest.TestCase):
    """Triplete pitagorice."""

    def test_usor_da_si_nu_corecte(self):
        da = 0
        for e in genereaza("5.07", "usor", 30, seed=5):
            a, b, c = triplet_din(e["enunt"])
            self.assertTrue(2 <= a < b < c <= 52, e)
            if e["raspuns"].startswith("da"):
                da += 1
                self.assertTrue(e_triplet(a, b, c), e)
            else:
                self.assertTrue(e["raspuns"].startswith("nu"), e)
                self.assertFalse(e_triplet(a, b, c), e)
                # e „aproape”: un singur număr mutat cu 1 sau 2 față de un triplet adevărat
                aproape = any(e_triplet(*t) for j in range(3) for d in (-2, -1, 1, 2)
                              for t in [tuple(v + d if k == j else v for k, v in enumerate((a, b, c)))])
                self.assertTrue(aproape, e)
        self.assertEqual(da, 15)

    def test_mediu_si_oral_numarul_lipsa_completeaza_tripletul(self):
        for nivel, n, c_max in (("mediu", 30, 100), ("oral", 15, 30)):
            for e in genereaza("5.07", nivel, n, seed=5):
                parti = re.search(r": \(?([\d?]+), ([\d?]+), ([\d?]+)\)?$", e["enunt"]).groups()
                self.assertEqual(parti.count("?"), 1, e)
                lipsa = numere(e["raspuns"])[0]
                t = tuple(lipsa if p == "?" else int(p) for p in parti)
                self.assertTrue(e_triplet(*t) and t[2] <= c_max, e)
                if nivel == "mediu":
                    k, p = numere(e["raspuns"])[1], triplet_din(e["raspuns"][e["raspuns"].index("×"):])
                    self.assertTrue(k >= 2 and tuple(k * v for v in p) == t, e)

    def test_greu_din_m_n_invers_si_combinare(self):
        familii = set()
        for e in genereaza("5.07", "greu", 30, seed=5):
            t = e["enunt"]
            if t.startswith("Construiește"):
                familii.add("din_m_n")
                m, n = numere(t)
                self.assertTrue(1 <= n < m <= 9, e)
                a, b, c = triplet_din(e["raspuns"])
                self.assertEqual((a, b, c), (m * m - n * n, 2 * m * n, m * m + n * n), e)
                self.assertTrue(e_triplet(a, b, c), e)
            elif t.startswith("Din ce"):
                familii.add("invers")
                a, b, c = triplet_din(t)
                m, n = numere(e["raspuns"])[:2]
                self.assertEqual((a, b, c), (m * m - n * n, 2 * m * n, m * m + n * n), e)
            else:
                familii.add("combinare")
                (a, b, c), (x, y, z) = [tuple(map(int, g)) for g in re.findall(r"\((\d+), (\d+), (\d+)\)", t)]
                self.assertTrue(e_triplet(a, b, c) and e_triplet(x, y, z), e)
                u, v, w = triplet_din(e["raspuns"])
                self.assertEqual((u, v, w), (abs(a * x - b * y), a * y + b * x, c * z), e)
                self.assertTrue(e_triplet(u, v, w), e)
        self.assertEqual(familii, {"din_m_n", "invers", "combinare"})

    def test_combinarea_din_fisa(self):
        """(3, 4, 5) cu (5, 12, 13) dă (33, 56, 65); (3, 4, 5) cu el însuși dă (7, 24, 25)."""
        self.assertTrue(e_triplet(33, 56, 65))
        self.assertEqual((abs(3 * 5 - 4 * 12), 3 * 12 + 4 * 5, 5 * 13), (33, 56, 65))
        self.assertEqual((abs(3 * 3 - 4 * 4), 3 * 4 + 4 * 3, 5 * 5), (7, 24, 25))


if __name__ == "__main__":
    unittest.main()
