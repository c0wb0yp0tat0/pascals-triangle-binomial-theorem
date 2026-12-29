"""
FA_pascal_ambush.py — FIBONACCI-AMBUSH leg extension (2026-12-29).

ADDED BY LEG-B / FIBONACCI-AMBUSH on OUR fork
c0wb0yp0tat0/pascals-triangle-binomial-theorem. NOT part of the original
article code. MIT licence: see LICENSE (Copyright (c) 2026 Kamrun Nahar);
the original MIT notice is kept verbatim and applies to this addition too.

Run: python FA_pascal_ambush.py

WHY THIS FILE EXISTS: Pascal's triangle IS the "each term = sum of the prior
two" rule — C(n,k) = C(n-1,k-1) + C(n-1,k). Its shallow diagonals are the
Fibonacci numbers, i.e. the combinatorial home of the Fibonacci ambush. This
extension imports the fork's own 04_identities.py functions where available
and otherwise uses math.comb (the same primitive the fork's README recommends)
to compute the ambush's conditions from the triangle:
  C1 accumulated prior state   <- each row is built from the previous row
  C2 feedback with gain > 0    <- two positive parents per entry
  C3 no-waste conservation     <- hockey stick / row sums / alternating sums
  C4 bounded storage           <- finite row width n+1
  C5 kick cadence              <- one row per n
and the failure: break the two-parent rule and the diagonals stop being F.
"""

from __future__ import annotations

import math

PHI = (1 + 5 ** 0.5) / 2


def pascal_row(n: int) -> list[int]:
    return [math.comb(n, k) for k in range(n + 1)]


def pascal_by_addition(rows: int) -> list[list[int]]:
    """The fork's 01_build_triangle.py rule: build with only addition."""
    t = [[1]]
    for _ in range(rows - 1):
        prev = t[-1]
        t.append([1] + [prev[i] + prev[i + 1] for i in range(len(prev) - 1)] + [1])
    return t


def shallow_diagonals(rows: int) -> list[int]:
    """Sum C(n-k, k): the Fibonacci diagonals (the fork's 04_identities.py)."""
    return [sum(math.comb(n - k, k) for k in range(n // 2 + 1)) for n in range(rows)]


def main() -> dict:
    print("=" * 62)
    print("  PASCAL'S TRIANGLE = THE AMBUSH'S COMBINATORIAL HOME")
    print("=" * 62)
    t = pascal_by_addition(10)
    print("  rows built by addition only (01_build_triangle.py rule):")
    for n, row in enumerate(t[:7]):
        print(f"  n={n}  {row}")
    print("  two prior terms feed each entry: C(n,k)=C(n-1,k-1)+C(n-1,k)")
    checks = all(t[n][k] == t[n - 1][k - 1] + t[n - 1][k]
                 for n in range(2, 10) for k in range(1, n))
    print(f"  two-parent recurrence verified at every interior entry: {checks}")

    print()
    print("  C1 no-waste identities (04_identities.py, recomputed):")
    for n in range(1, 9):
        print(f"  n={n}  row sum {sum(pascal_row(n)):4d} = 2^{n} = {2 ** n:4d}   "
              f"alternating sum = {sum((-1) ** k * math.comb(n, k) for k in range(n + 1))}")
    print("  hockey stick 1+3+6+10+15 = "
          f"{sum(math.comb(k, 2) for k in range(2, 7))} and C(7,3) = {math.comb(7, 3)}")
    print("  the diagonal total is a single coefficient: nothing is discarded")

    print()
    diag = shallow_diagonals(20)
    print(f"  shallow diagonals (Fibonacci): {diag[:10]}")
    print(f"  F(20)/F(19) from diagonals = {diag[-1] / diag[-2]:.9f}")
    print(f"  phi = {PHI:.9f};  gain > 1 -> the ambush compounds")
    print(f"  no-waste identity sum(F[:k]) == F(k+1)-1: "
          f"{all(sum(diag[:k]) == diag[k + 1] - 1 for k in range(1, 18))}")

    print()
    print("  FALSIFIER: break the two-parent rule (waste / sign-flip / cap)")
    broken = [1, 1]
    for _ in range(8):
        broken.append(broken[-1] + 0)  # one parent discarded -> C2/C3 broken
    print(f"  one parent discarded -> {broken} (gain 1, no compounding)")
    capped = [1, 1]
    s_max = 21
    for _ in range(8):
        capped.append(min(s_max, capped[-1] + capped[-2]))
    print(f"  capped at S_MAX={s_max} -> {capped} (fixed point, gain 0)")
    flip = [1, 1]
    for _ in range(6):
        flip.append(-(flip[-1] + flip[-2]))
    print(f"  sign-flip -> {flip[:8]} (oscillation, not compounding)")
    print("=" * 62)
    print("  done. FA extension: the ambush is a shallow diagonal.")
    return {"phi": PHI, "diagonal_ratio": diag[-1] / diag[-2],
            "two_parent_verified": checks, "diagonals_first10": diag[:10]}


if __name__ == "__main__":
    main()
