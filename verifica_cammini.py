# Copyright 2026 Davide Colleluori
# SPDX-License-Identifier: Apache-2.0
"""Verifica esatta dei maggioranti di Frobenius per gli estremi di P3 e P4."""

from fractions import Fraction
from math import isqrt


def arctan_interval(inverse):
    terms = 32
    lower = sum(
        Fraction((-1) ** k, (2 * k + 1) * inverse ** (2 * k + 1))
        for k in range(terms)
    )
    return lower, lower + Fraction(1, (2 * terms + 1) * inverse ** (2 * terms + 1))


def pi_interval():
    lower_5, upper_5 = arctan_interval(5)
    lower_239, upper_239 = arctan_interval(239)
    return 16 * lower_5 - 4 * upper_239, 16 * upper_5 - 4 * lower_239


def sqrt_interval(value):
    scale = 10**40
    root = isqrt(value * scale**2)
    lower, upper = Fraction(root, scale), Fraction(root + 1, scale)
    assert lower**2 < value < upper**2
    return lower, upper


def phase_error(time, eigenvalue, target_in_pi, pi):
    """Maggiora la corda con l'arco verso una fase congruente al bersaglio."""
    eigen_lower, eigen_upper = eigenvalue
    pi_lower, pi_upper = pi
    # Sceglie un multiplo intero di 2π con soli razionali.
    midpoint_in_pi = time * (eigen_lower + eigen_upper) / (pi_lower + pi_upper)
    winding = (midpoint_in_pi - target_in_pi + 1) // 2
    angle = target_in_pi + 2 * winding
    target_lower, target_upper = sorted((angle * pi_lower, angle * pi_upper))
    return max(abs(time * eigen_lower - target_upper),
               abs(time * eigen_upper - target_lower))


def path_action(vector):
    return tuple(left + right for left, right in zip((0, *vector[:-1]), (*vector[1:], 0)))


def verify_reflection_spaces():
    for parity in (1, -1):
        end = (1, 0, 0, parity)
        middle = (0, 1, parity, 0)
        assert tuple(reversed(end)) == tuple(parity * x for x in end)
        assert tuple(reversed(middle)) == tuple(parity * x for x in middle)
        assert path_action(end) == middle
        assert path_action(middle) == tuple(x + parity * y for x, y in zip(end, middle))

    # Su P3 l'autovettore antisimmetrico genera il nucleo.
    assert path_action((1, 0, -1)) == (0, 0, 0)
    # Sul complemento simmetrico A^2 = 2I.
    for vector in ((1, 0, 1), (0, 1, 0)):
        assert path_action(path_action(vector)) == tuple(2 * x for x in vector)
    print("Bersagli spettrali verificati: P3 = -J3, P4 = (I+iJ4)/sqrt(2).")


def verify_times(graph, phases, times, bounds, pi):
    assert len(times) == len(bounds)
    previous = 0
    for level, (time, bound) in enumerate(zip(times, bounds), start=1):
        errors = (phase_error(time, eigenvalue, target, pi) for eigenvalue, target in phases)
        # Ogni autovalore positivo ha un opposto con fase coniugata.
        # L'eventuale autovalore zero contribuisce esattamente zero.
        squared_upper = 2 * sum(error**2 for error in errors)
        assert previous < time
        assert squared_upper < bound**2
        assert bound < Fraction(1, 2**level)
        assert bound < Fraction(1, 2)  # Sotto il modulo delle voci che si certificano.
        print(f"{graph}: k={level}, t={time}, errore Frobenius < {bound} < 2^(-{level}).")
        previous = time


if __name__ == "__main__":
    verify_reflection_spaces()
    pi = pi_interval()
    sqrt_5 = sqrt_interval(5)
    phi = tuple((1 + endpoint) / 2 for endpoint in sqrt_5)
    phi_minus_one = tuple(endpoint - 1 for endpoint in phi)
    verify_times(
        "P3", ((sqrt_interval(2), Fraction(1)),),
        (20, 60, 291, 331, 642),
        (Fraction(3, 64), Fraction(55, 1024), Fraction(11, 512),
         Fraction(13, 1024), Fraction(67, 8192)),
        pi,
    )
    verify_times(
        "P4", ((phi, Fraction(1, 4)), (phi_minus_one, Fraction(-1, 4))),
        (2276, 5204, 1585023, 2486214, 2891203),
        (Fraction(53, 256), Fraction(109, 1024), Fraction(53, 1024),
         Fraction(101, 4096), Fraction(101, 8192)),
        pi,
    )
