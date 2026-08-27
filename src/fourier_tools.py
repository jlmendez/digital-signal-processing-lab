"""FFT, Parseval checks and spectral leakage diagnostics."""
from __future__ import annotations

import numpy as np


def one_sided_fft(signal, fs: float, window=None):
    x = np.asarray(signal,float)
    w = np.ones(len(x)) if window is None else np.asarray(window,float)
    xw = (x-x.mean())*w
    spec = np.fft.rfft(xw)
    freq = np.fft.rfftfreq(len(x), 1/fs)
    amp = 2*np.abs(spec)/max(w.sum(),1.0)
    return freq, amp


def parseval_error(signal):
    x = np.asarray(signal,float)
    time_energy = np.sum(np.abs(x)**2)
    spectrum = np.fft.fft(x)
    freq_energy = np.sum(np.abs(spectrum)**2)/len(x)
    return float(abs(time_energy-freq_energy)/max(time_energy,1e-12))


def leakage_ratio(signal, fs: float, target_hz: float, bandwidth_hz: float = 2.0):
    x = np.asarray(signal,float)
    f = np.fft.rfftfreq(len(x), 1/fs)
    power = np.abs(np.fft.rfft(x))**2
    main = np.abs(f-target_hz) <= bandwidth_hz
    return float(power[~main].sum()/max(power.sum(),1e-12))
