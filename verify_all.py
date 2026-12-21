import random
from fractions import Fraction

def main():
    rng = random.Random(20103)
    for _ in range(5000):
        a = Fraction(rng.randint(10, 70), 100)
        da = Fraction(rng.randint(1, 25), 100)
        p0 = Fraction(rng.randint(10, 70), 100)
        dp = Fraction(rng.randint(1, 25), 100)
        assert (a + da) * (p0 + dp) - a * p0 == a * dp + p0 * da + da * dp > a * dp + p0 * da

        r1 = Fraction(rng.randint(1, 10), 1)
        r0 = r1 + Fraction(rng.randint(1, 10), 1)
        cA = Fraction(rng.randint(50, 500), 1)
        cI = Fraction(rng.randint(10, 1000), 1)
        assert ((r0 - r1) * cA - cI > 0) == (cI < (r0 - r1) * cA)

        T = Fraction(rng.randint(240, 720), 1)
        k1 = Fraction(rng.randint(2, 8), 1)
        k2 = k1 + Fraction(rng.randint(1, 12), 1)
        assert T / k1 - T / k2 == (T * (k2 - k1)) / (k1 * k2) > 0

    # Exact Lean RatQ witness
    a, da, p0, dp = Fraction(1, 2), Fraction(1, 5), Fraction(2, 5), Fraction(1, 4)
    assert (a + da) * (p0 + dp) - a * p0 == Fraction(51, 200)
    assert Fraction(480, 4) - Fraction(480, 8) == Fraction(60)
    assert (3 - 1) * 200 - 150 > 0
    print("HLTH-20103 VERIFY_ALL_PASS (5000 randomized Fraction trials + exact witness)")

if __name__ == "__main__":
    main()
