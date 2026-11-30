"""Check the correlated detector model with finite instruments and Fourier sums."""

from __future__ import annotations

from itertools import product
import math

import numpy as np

from core_checks import X, Y, Z, haar_state, kron_all, measure_and_discard

SEED = 20261130113257
TOLERANCE = 2e-12


def interleaved_check(rng):
    """Compare physical sequential instruments and fixed-branch likelihoods."""
    law = np.array([0.42, 0.18, 0.08, 0.32])
    psi = haar_state(rng, 2)
    target = np.outer(psi, psi.conj())
    mixed = np.eye(4, dtype=complex) / 4
    models = [(target, target), (mixed, mixed), (mixed, target), (target, mixed)]
    joint_states = [kron_all(factors) for factors in models]
    schedule = (0, 2, 3, 1)
    errors = list(product((0, 1), repeat=4))
    probabilities = []
    expected_probabilities = []
    for report in product((0, 1), repeat=4):
        axes = (Z, X if report[0] else Y, Z if report[1] else X, Y if report[2] else X)
        actual = np.zeros(len(models))
        for error in errors:
            weight = law[2 * error[0] + error[1]] * law[2 * error[2] + error[3]]
            states = joint_states
            unread = list(range(4))
            for site, axis, observed in zip(schedule, axes, report):
                position = unread.index(site)
                bit = observed ^ error[site]
                states = [measure_and_discard(state, position, axis, bit, 0) for state in states]
                unread.remove(site)
            actual += weight * np.array([np.trace(state).real for state in states])
        probabilities.append(actual)

        branches = [None] * len(schedule)
        for site, axis, observed in zip(schedule, axes, report):
            _, vectors = np.linalg.eigh(axis)
            branches[site] = vectors[:, [1 - observed, observed]]
        copy_bases = (kron_all(branches[:2]), kron_all(branches[2:]))
        effects = [basis @ np.diag(law) @ basis.conj().T for basis in copy_bases]
        expected_probabilities.append([
            np.prod([np.trace(state @ effect).real for state, effect in zip(model, effects)])
            for model in models
        ])

    probabilities = np.stack(probabilities)
    target_reports, mixed_reports, first_hybrid, second_hybrid = probabilities.T
    full_kl = float(np.sum(target_reports * np.log(target_reports / mixed_reports)))
    hybrid_kl = float(np.sum(target_reports * (
        np.log(target_reports / first_hybrid) + np.log(target_reports / second_hybrid)
    )))
    return {
        "full_transcripts": len(probabilities),
        "maximum_branch_probability_error": float(np.max(np.abs(probabilities - expected_probabilities))),
        "maximum_probability_sum_error": float(np.max(np.abs(probabilities.sum(axis=0) - 1))),
        "hybrid_relative_entropy_error": abs(full_kl - hybrid_kl),
    }


def detector_examples(rng):
    """Verify both collision and distinguishability against explicit output laws."""
    rows = []
    for n in (2, 4, 8):
        d = 2**n
        labels = np.arange(d)
        psi = haar_state(rng, n)
        born = np.abs(psi)**2
        values = np.array(list(product((0, 1), repeat=n)))
        switches = np.count_nonzero(np.diff(values, axis=1), axis=1)
        signs = (-1) ** ((values @ values.T) % 2)
        eta = 0.23
        biased_parity = 0.6
        markov_factor = (1 - eta)**2 + eta**2
        laws = {
            "uniform": (np.full(d, 1 / d), 0),
            "common_flip": (0.5 * ((labels == 0) | (labels == d - 1)), 0.5 - 1 / d),
            "symmetric_markov": (
                0.5 * eta**switches * (1 - eta)**(n - 1 - switches),
                0.5 * markov_factor**(n - 1) - 1 / d,
            ),
            "single_parity": ((1 + biased_parity * signs[-1]) / d, biased_parity**2 / d),
        }
        for name, (law, expected_collision) in laws.items():
            reported = law[np.bitwise_xor.outer(labels, labels)] @ born
            collision = float(np.sum((law - 1 / d)**2))
            spectrum = signs @ law
            target_modes = signs @ born
            direct_chi_squared = float(d * np.sum((reported - 1 / d)**2))
            spectral_chi_squared = float(np.sum((spectrum[1:] * target_modes[1:])**2))
            maximum_marginal_bias = float(np.max(np.abs(values.T @ law - 0.5)))
            spectral_weight_error = abs(float(np.sum(spectrum[1:]**2)) - d * collision)
            parity_error = (
                abs(direct_chi_squared - (biased_parity * target_modes[-1])**2)
                if name == "single_parity" else 0.0
            )
            rows.append({
                "n": n,
                "error_law": name,
                "centered_collision": collision,
                "reported_chi_squared": direct_chi_squared,
                "maximum_identity_error": max(
                    abs(float(law.sum()) - 1), abs(float(reported.sum()) - 1),
                    abs(collision - expected_collision), abs(direct_chi_squared - spectral_chi_squared),
                    maximum_marginal_bias, spectral_weight_error, parity_error,
                ),
            })
    return rows


def run_checks():
    rng = np.random.default_rng(SEED)
    interleaved = interleaved_check(rng)
    examples = detector_examples(rng)
    maximum_error = max(
        interleaved["maximum_branch_probability_error"],
        interleaved["maximum_probability_sum_error"],
        interleaved["hybrid_relative_entropy_error"],
        *(row["maximum_identity_error"] for row in examples),
    )
    if not math.isfinite(maximum_error) or maximum_error > TOLERANCE:
        raise AssertionError(f"Correlated reporting identity discrepancy: {maximum_error}")
    return {
        "status": "pass",
        "seed": SEED,
        "tolerance": TOLERANCE,
        "maximum_identity_error": maximum_error,
        "interleaved": interleaved,
        "detector_examples": examples,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run_checks(), indent=2))
