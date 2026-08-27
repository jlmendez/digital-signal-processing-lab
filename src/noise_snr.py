"""Noise generation and basic SNR calculations."""
from __future__ import annotations

import numpy as np


def rms(x: np.ndarray) -> float:
    x = np.asarray(x, dtype=float)
    return float(np.sqrt(np.mean(x ** 2)))


def snr_db(signal: np.ndarray, noise: np.ndarray) -> float:
    return 20.0 * np.log10(rms(signal) / rms(noise))


def white_noise(n: int, rng: np.random.Generator) -> np.ndarray:
    return rng.normal(size=n)


def colored_noise(n: int, exponent: float, rng: np.random.Generator) -> np.ndarray:
    """Approximate 1/f**exponent noise using frequency-domain shaping."""
    frequencies = np.fft.rfftfreq(n)
    spectrum = rng.normal(size=len(frequencies)) + 1j * rng.normal(size=len(frequencies))
    scale = np.ones_like(frequencies)
    scale[1:] = frequencies[1:] ** (-exponent / 2.0)
    spectrum *= scale
    spectrum[0] = 0
    x = np.fft.irfft(spectrum, n=n)
    return x / np.std(x)


def demo(seed: int = 42) -> None:
    rng = np.random.default_rng(seed)
    fs = 1000
    t = np.arange(fs) / fs
    signal = np.sin(2 * np.pi * 50 * t)
    noise = 0.2 * white_noise(len(t), rng)
    print(f"SNR = {snr_db(signal, noise):.2f} dB")
    print("Pink noise std:", colored_noise(len(t), 1.0, rng).std())
    print("Brown noise std:", colored_noise(len(t), 2.0, rng).std())


if __name__ == "__main__":
    demo()
