"""FFT, STFT and wavelet examples on synthetic signals."""
from __future__ import annotations

import numpy as np
import pywt
from scipy.signal import stft


def make_signal(fs: float = 500.0, seconds: float = 4.0) -> tuple[np.ndarray, np.ndarray]:
    t = np.arange(int(fs * seconds)) / fs
    x = np.sin(2 * np.pi * 12 * t) + 0.45 * np.sin(2 * np.pi * 40 * t)
    x += 0.8 * np.exp(-((t - 2.4) / 0.12) ** 2) * np.sin(2 * np.pi * 80 * t)
    return t, x


def dominant_fft_frequencies(x: np.ndarray, fs: float, top_n: int = 5) -> list[tuple[float, float]]:
    spectrum = np.abs(np.fft.rfft(x))
    freq = np.fft.rfftfreq(len(x), 1 / fs)
    indices = np.argsort(spectrum)[-top_n:][::-1]
    return [(float(freq[i]), float(spectrum[i])) for i in indices]


def demo() -> None:
    fs = 500.0
    _, x = make_signal(fs)
    print("FFT peaks:", dominant_fft_frequencies(x, fs))
    f, t, z = stft(x, fs=fs, nperseg=256, noverlap=192)
    print("STFT shape:", z.shape, "frequency bins:", len(f), "time bins:", len(t))
    scales = np.arange(1, 129)
    coeff, freqs = pywt.cwt(x, scales, "morl", sampling_period=1 / fs)
    print("CWT shape:", coeff.shape, "frequency range:", (freqs.min(), freqs.max()))


if __name__ == "__main__":
    demo()
