import numpy as np

from src.noise_snr import colored_noise, rms, snr_db


def test_rms_of_unit_sine():
    t = np.linspace(0, 1, 10000, endpoint=False)
    signal = np.sin(2 * np.pi * 10 * t)
    assert abs(rms(signal) - 1 / np.sqrt(2)) < 1e-3


def test_equal_rms_gives_zero_db_snr():
    signal = np.ones(100)
    noise = np.ones(100)
    assert abs(snr_db(signal, noise)) < 1e-12


def test_colored_noise_is_normalized_and_finite():
    rng = np.random.default_rng(42)
    x = colored_noise(4096, exponent=1.0, rng=rng)
    assert np.isfinite(x).all()
    assert abs(np.std(x) - 1.0) < 1e-10
