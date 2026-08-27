"""Time-frequency resolution experiments with spectrograms."""
from __future__ import annotations

import numpy as np
from scipy.signal import chirp, spectrogram


def make_chirp(fs: float = 1000.0, seconds: float = 3.0):
    t = np.arange(int(fs * seconds)) / fs
    x = chirp(t, f0=20, f1=350, t1=seconds, method="linear")
    return t, x


def compare_windows(x: np.ndarray, fs: float, windows=(64, 128, 256, 512)) -> dict:
    results = {}
    for nperseg in windows:
        f, t, sxx = spectrogram(x, fs=fs, nperseg=nperseg,
                                noverlap=int(nperseg * 0.75), mode="magnitude")
        results[nperseg] = {
            "frequency_resolution_hz": float(fs / nperseg),
            "time_step_s": float(np.median(np.diff(t))),
            "shape": sxx.shape,
        }
    return results


def demo() -> None:
    fs = 1000.0
    _, x = make_chirp(fs)
    for window, info in compare_windows(x, fs).items():
        print(window, info)


if __name__ == "__main__":
    demo()
