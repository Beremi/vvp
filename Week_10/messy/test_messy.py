"""Testy chování messy.py – musí projít před úklidem i po něm."""

import math

import numpy as np
import pytest

from messy import append_sample, noisy_signal, rms, safe_mean


def test_noisy_signal_shape_and_reproducibility() -> None:
    a = noisy_signal(1000, seed=1)
    b = noisy_signal(1000, seed=1)
    assert a.shape == (1000,)
    np.testing.assert_array_equal(a, b)  # stejné semínko → stejná data


def test_noisy_signal_noise_statistics() -> None:
    n = 20_000
    t = np.linspace(0, 1, n)
    noise = noisy_signal(n, seed=3, noise=0.1) - np.sin(2 * np.pi * t)
    assert abs(noise.mean()) < 0.01  # střední hodnota šumu ≈ 0 (3σ/√n ≈ 0.002)
    assert noise.std() == pytest.approx(0.1, rel=0.05)


def test_append_sample_with_explicit_list() -> None:
    assert append_sample(3, [1, 2]) == [1, 2, 3]


@pytest.mark.parametrize(("values", "expected"), [([1, 2, 3], 2.0), ([2.5], 2.5)])
def test_safe_mean_values(values: list[float], expected: float) -> None:
    assert safe_mean(values) == pytest.approx(expected)


@pytest.mark.parametrize("values", [None, []])
def test_safe_mean_returns_none(values: list[float] | None) -> None:
    assert safe_mean(values) is None  # type: ignore[arg-type]


def test_rms_known_values() -> None:
    assert rms([3, -3, 3, -3]) == pytest.approx(3.0)
    assert rms(np.ones(5)) == pytest.approx(1.0)
    assert rms([1, 2]) == pytest.approx(math.sqrt(2.5))
