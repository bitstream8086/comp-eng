#!/usr/bin/env python3
"""Small, explicitly idealised two-state quantum model for PHY-202.

This teaching program uses only the Python standard library. Its seeded samples
are pseudo-random computational outcomes, not physical quantum measurements.
The relaxation/dephasing model is phenomenological and is not a device model.
Run: python3 quantum_two_state.py
Tests: python3 quantum_two_state.py --self-test
"""
from __future__ import annotations

import math
import random
import sys
import unittest
from typing import Sequence

ComplexVector = tuple[complex, ...]
ComplexMatrix = tuple[tuple[complex, ...], ...]

TOL = 1e-10
HADAMARD: ComplexMatrix = (
    (1 / math.sqrt(2), 1 / math.sqrt(2)),
    (1 / math.sqrt(2), -1 / math.sqrt(2)),
)
PAULI_X: ComplexMatrix = (
    (0, 1),
    (1, 0),
)


def as_vector(values: Sequence[complex]) -> ComplexVector:
    """Return an immutable complex vector and reject an empty input."""
    vector = tuple(complex(value) for value in values)
    if not vector:
        raise ValueError("A vector must contain at least one component.")
    return vector


def inner(left: Sequence[complex], right: Sequence[complex]) -> complex:
    """Return <left|right>, conjugating the components of the first vector."""
    if len(left) != len(right) or not left:
        raise ValueError("Inner-product vectors must have the same non-zero length.")
    return sum(complex(a).conjugate() * complex(b)
               for a, b in zip(left, right))


def norm_squared(vector: Sequence[complex]) -> float:
    """Return <v|v> as a real number, allowing for round-off."""
    value = inner(vector, vector)
    if abs(value.imag) > TOL:
        raise ArithmeticError("A vector norm unexpectedly has an imaginary part.")
    return float(value.real)


def normalise(vector: Sequence[complex]) -> ComplexVector:
    """Return a unit-norm vector; reject a zero vector."""
    values = as_vector(vector)
    squared = norm_squared(values)
    if squared <= TOL:
        raise ValueError("The zero vector cannot be normalised.")
    scale = math.sqrt(squared)
    return tuple(value / scale for value in values)


def dagger(matrix: Sequence[Sequence[complex]]) -> ComplexMatrix:
    """Return the conjugate transpose of a non-empty rectangular matrix."""
    rows = tuple(tuple(complex(value) for value in row) for row in matrix)
    if not rows or not rows[0]:
        raise ValueError("A matrix must have at least one row and column.")
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("Matrix rows must have equal lengths.")
    return tuple(
        tuple(rows[row][column].conjugate() for row in range(len(rows)))
        for column in range(width)
    )


def matvec(matrix: Sequence[Sequence[complex]],
           vector: Sequence[complex]) -> ComplexVector:
    """Multiply a rectangular matrix by a compatible vector."""
    rows = tuple(tuple(complex(value) for value in row) for row in matrix)
    values = as_vector(vector)
    if not rows or any(len(row) != len(values) for row in rows):
        raise ValueError("Matrix columns must match the vector length.")
    return tuple(sum(value * component for value, component in zip(row, values))
                 for row in rows)


def matmul(left: Sequence[Sequence[complex]],
           right: Sequence[Sequence[complex]]) -> ComplexMatrix:
    """Multiply two compatible non-empty rectangular matrices."""
    a = tuple(tuple(complex(value) for value in row) for row in left)
    b = tuple(tuple(complex(value) for value in row) for row in right)
    if not a or not a[0] or not b or not b[0]:
        raise ValueError("Matrices must be non-empty.")
    if any(len(row) != len(a[0]) for row in a):
        raise ValueError("Left matrix rows must have equal lengths.")
    if any(len(row) != len(b[0]) for row in b):
        raise ValueError("Right matrix rows must have equal lengths.")
    if len(a[0]) != len(b):
        raise ValueError("Matrix dimensions are incompatible.")
    columns = tuple(zip(*b))
    return tuple(
        tuple(sum(x * y for x, y in zip(row, column)) for column in columns)
        for row in a
    )


def is_unitary(matrix: Sequence[Sequence[complex]],
               tolerance: float = TOL) -> bool:
    """Check U†U = I for a square matrix."""
    try:
        rows = tuple(tuple(complex(value) for value in row) for row in matrix)
        if not rows or any(len(row) != len(rows) for row in rows):
            return False
        product = matmul(dagger(rows), rows)
    except (TypeError, ValueError):
        return False
    for i, row in enumerate(product):
        for j, value in enumerate(row):
            expected = 1.0 if i == j else 0.0
            if abs(value - expected) > tolerance:
                return False
    return True


def born_probabilities(state: Sequence[complex]) -> tuple[float, ...]:
    """Return Born probabilities for an already-normalised state."""
    values = as_vector(state)
    squared_norm = norm_squared(values)
    if not math.isclose(squared_norm, 1.0, rel_tol=TOL, abs_tol=TOL):
        raise ValueError("Born probabilities require a normalised state.")
    probabilities = tuple(float(abs(value) ** 2) for value in values)
    if not math.isclose(sum(probabilities), 1.0, rel_tol=TOL, abs_tol=TOL):
        raise ArithmeticError("Probabilities do not sum to one.")
    return probabilities


def sample_counts(state: Sequence[complex], shots: int, seed: int) -> tuple[int, ...]:
    """Generate reproducible pseudo-random outcome counts from Born weights."""
    if isinstance(shots, bool) or not isinstance(shots, int) or shots <= 0:
        raise ValueError("shots must be a positive integer.")
    probabilities = born_probabilities(state)
    generator = random.Random(seed)
    outcomes = generator.choices(range(len(probabilities)),
                                 weights=probabilities, k=shots)
    return tuple(outcomes.count(index) for index in range(len(probabilities)))


def density_matrix(state: Sequence[complex]) -> ComplexMatrix:
    """Return |psi><psi| for a normalised pure state."""
    values = as_vector(state)
    born_probabilities(values)  # also validates the norm
    return tuple(
        tuple(values[i] * values[j].conjugate() for j in range(len(values)))
        for i in range(len(values))
    )


def validate_two_state_density(rho: Sequence[Sequence[complex]]) -> ComplexMatrix:
    """Validate and return a 2x2 positive semidefinite, unit-trace density matrix."""
    matrix = tuple(tuple(complex(value) for value in row) for row in rho)
    if len(matrix) != 2 or any(len(row) != 2 for row in matrix):
        raise ValueError("This course model accepts only 2x2 density matrices.")
    if abs(matrix[0][0].imag) > TOL or abs(matrix[1][1].imag) > TOL:
        raise ValueError("Density-matrix populations must be real.")
    if abs(matrix[0][1] - matrix[1][0].conjugate()) > TOL:
        raise ValueError("A density matrix must be Hermitian.")
    trace = matrix[0][0].real + matrix[1][1].real
    if not math.isclose(trace, 1.0, rel_tol=TOL, abs_tol=TOL):
        raise ValueError("Density-matrix trace must equal one.")
    p0, p1 = matrix[0][0].real, matrix[1][1].real
    determinant = p0 * p1 - abs(matrix[0][1]) ** 2
    if p0 < -TOL or p1 < -TOL or determinant < -TOL:
        raise ValueError("Density matrix must be positive semidefinite.")
    return matrix


def evolve_relaxation_dephasing(
    rho: Sequence[Sequence[complex]],
    duration: float,
    t1: float,
    t2: float,
) -> ComplexMatrix:
    """Apply a simple zero-temperature two-state relaxation/coherence model.

    Excited-state population decays as exp(-duration/t1); the off-diagonal
    coherence decays as exp(-duration/t2). The simplified model requires
    0 < t2 <= 2*t1. It omits thermal excitation, control errors and device detail.
    """
    matrix = validate_two_state_density(rho)
    if not all(math.isfinite(value) for value in (duration, t1, t2)):
        raise ValueError("duration, t1 and t2 must be finite.")
    if duration < 0 or t1 <= 0 or t2 <= 0:
        raise ValueError("duration must be non-negative and t1/t2 positive.")
    if t2 > 2 * t1 + TOL:
        raise ValueError("The simple model requires t2 <= 2*t1.")

    excited_initial = matrix[1][1].real
    excited_final = excited_initial * math.exp(-duration / t1)
    ground_final = 1.0 - excited_final
    coherence_factor = math.exp(-duration / t2)
    evolved: ComplexMatrix = (
        (complex(ground_final), matrix[0][1] * coherence_factor),
        (matrix[1][0] * coherence_factor, complex(excited_final)),
    )
    return validate_two_state_density(evolved)


class QuantumTwoStateTests(unittest.TestCase):
    def test_normalise_and_born_probabilities(self) -> None:
        state = normalise((1, 1j))
        self.assertAlmostEqual(norm_squared(state), 1.0)
        self.assertEqual(born_probabilities(state), (0.5, 0.5))

    def test_zero_vector_rejected(self) -> None:
        with self.assertRaises(ValueError):
            normalise((0, 0))

    def test_inner_product_uses_conjugation(self) -> None:
        self.assertEqual(inner((1j,), (1j,)), 1 + 0j)

    def test_hadamard_and_pauli_x_are_unitary(self) -> None:
        self.assertTrue(is_unitary(HADAMARD))
        self.assertTrue(is_unitary(PAULI_X))
        self.assertFalse(is_unitary(((1, 1), (0, 1))))

    def test_unitary_preserves_norm(self) -> None:
        state = normalise((1, 2j))
        transformed = matvec(HADAMARD, state)
        self.assertAlmostEqual(norm_squared(transformed), 1.0)

    def test_matrix_product_and_adjoint(self) -> None:
        product = matmul(HADAMARD, HADAMARD)
        self.assertAlmostEqual(product[0][0].real, 1.0)
        self.assertAlmostEqual(product[0][1].real, 0.0)
        self.assertEqual(dagger(((1j, 0), (0, -1j)))[0][0], -1j)

    def test_seeded_sampling_is_reproducible(self) -> None:
        state = normalise((1, 1))
        self.assertEqual(sample_counts(state, 500, 73),
                         sample_counts(state, 500, 73))
        self.assertEqual(sum(sample_counts(state, 500, 73)), 500)

    def test_density_matrix_is_valid(self) -> None:
        rho = density_matrix(normalise((1, 1j)))
        self.assertAlmostEqual(rho[0][1].imag, -0.5)
        self.assertEqual(validate_two_state_density(rho), rho)

    def test_relaxation_and_coherence_decay(self) -> None:
        rho = density_matrix(normalise((1, 1)))
        evolved = evolve_relaxation_dephasing(rho, 1.0, 2.0, 2.0)
        self.assertAlmostEqual(evolved[1][1].real, 0.5 * math.exp(-0.5))
        self.assertAlmostEqual(evolved[0][1].real, 0.5 * math.exp(-0.5))
        self.assertAlmostEqual(
            evolved[0][0].real + evolved[1][1].real, 1.0
        )

    def test_inconsistent_noise_times_rejected(self) -> None:
        rho = density_matrix(normalise((1, 1)))
        with self.assertRaises(ValueError):
            evolve_relaxation_dephasing(rho, 1.0, 1.0, 3.0)


def main() -> int:
    if "--self-test" in sys.argv[1:]:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(
            QuantumTwoStateTests
        )
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        return 0 if result.wasSuccessful() else 1

    state = normalise((1, 1j))
    probabilities = born_probabilities(state)
    counts = sample_counts(state, shots=1000, seed=73)
    print("PHY-202 ideal two-state demonstration")
    print("State:", state)
    print("Born probabilities:", probabilities)
    print("Seeded pseudo-random counts (not physical measurement):", counts)
    rho = density_matrix(state)
    evolved = evolve_relaxation_dephasing(rho, duration=1.0, t1=2.0, t2=2.0)
    print("Illustrative density matrix after simple noise model:", evolved)
    print("Model only: no physical quantum system was measured.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
