"""Butterworth and notch filter design examples."""
from __future__ import annotations

import numpy as np
from scipy.signal import butter, filtfilt, freqz, iirnotch


def butter_bandpass(low: float, high: float, fs: float, order: int = 4):
    if not 0 < low < high < fs / 2:
        raise ValueError("Band must lie inside (0, Nyquist)")
    return butter(order, [low, high], btype="bandpass", fs=fs)


def notch(f0: float, quality: float, fs: float):
    return iirnotch(f0, quality, fs=fs)


def demo() -> None:
    fs = 500.0
    t = np.arange(int(4 * fs)) / fs
    x = np.sin(2 * np.pi * 15 * t) + 0.5 * np.sin(2 * np.pi * 60 * t)
    b, a = butter_bandpass(8, 25, fs)
    y = filtfilt(b, a, x)
    w, h = freqz(b, a, fs=fs)
    print("Filtered RMS:", np.sqrt(np.mean(y ** 2)))
    print("Peak filter gain frequency:", w[np.argmax(np.abs(h))])
    bn, an = notch(60, 30, fs)
    print("Notch coefficients:", bn, an)


if __name__ == "__main__":
    demo()
