"""2.02 - Înmulțirea cu 11 și cu 111, 22, 33: prima cifră, sumele vecinilor, ultima cifră, citite de la stânga."""
from nucleu import concept, _fara_zero_final


def _cifre(n):
    return [int(c) for c in str(n)]


def _fara_transport(n):
    """Adevărat dacă la n × 11 nicio sumă de vecini nu trece de 9."""
    c = _cifre(n)
    return all(c[j] + c[j + 1] <= 9 for j in range(len(c) - 1))


@concept("2.02")
def ex_2_02(nivel, rng, i=0):
    """×11: prima cifră | sumele vecinilor | ultima cifră; ×111: sume de câte trei; ×22 și ×33: întâi ×2 sau ×3, apoi ×11.

    Ușor: ab × 11 cu a + b ≤ 9 și b ≥ 1 (fără transport).
    Mediu: pe rând (i % 2): ab × 11 cu a + b ≥ 10 (cu transport); abc × 11 fără transport (a + b ≤ 9, b + c ≤ 9, c ≥ 1).
    Greu: trei familii, pe rând (i % 3):
          ×111: ab × 111 (b ≥ 1, transportul e voie) sau abc × 111 cu a + b + c ≤ 9 (fără transport), în părți egale;
          ab × 22 cu ab în 12..49 sau ab × 33 cu ab în 12..33, fără 0 final (dublul sau triplul rămâne de două cifre);
          abc × 11 cu cel puțin un transport, sau abcd × 11 (1001..9999, fără 0 final), în părți egale.
    Oral: ab × 11 cu a + b ≤ 9 și b ≥ 1.
    """
    def ex(a, m):
        return {"enunt": f"{a} × {m}", "raspuns": str(a * m)}
    if nivel in ("usor", "oral"):
        while True:
            a = _fara_zero_final(rng, 12, 99)
            if _fara_transport(a):
                return ex(a, 11)
    if nivel == "mediu":
        if i % 2 == 0:
            while True:
                a = _fara_zero_final(rng, 12, 99)
                if not _fara_transport(a):
                    return ex(a, 11)
        while True:
            a = _fara_zero_final(rng, 101, 999)
            if _fara_transport(a):
                return ex(a, 11)
    familie = i % 3
    if familie == 0:
        if rng.random() < 0.5:
            return ex(_fara_zero_final(rng, 12, 99), 111)
        while True:
            a = _fara_zero_final(rng, 101, 999)
            if sum(_cifre(a)) <= 9:
                return ex(a, 111)
    if familie == 1:
        if rng.random() < 0.5:
            return ex(_fara_zero_final(rng, 12, 49), 22)
        return ex(_fara_zero_final(rng, 12, 33), 33)
    if rng.random() < 0.5:
        while True:
            a = _fara_zero_final(rng, 101, 999)
            if not _fara_transport(a):
                return ex(a, 11)
    return ex(_fara_zero_final(rng, 1001, 9999), 11)
