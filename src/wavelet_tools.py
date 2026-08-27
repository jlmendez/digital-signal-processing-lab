"""Continuous-wavelet helpers for localized transient analysis."""
from __future__ import annotations

import numpy as np
import pywt


def cwt_power(signal, fs: float, frequencies=None, wavelet='morl'):
    x = np.asarray(signal,float)
    if frequencies is None:
        frequencies = np.geomspace(max(.5, fs/len(x)), fs/2*.95, 80)
    central = pywt.central_frequency(wavelet)
    scales = central*fs/np.asarray(frequencies)
    coef, _ = pywt.cwt(x, scales, wavelet, sampling_period=1/fs)
    return np.asarray(frequencies), np.abs(coef)**2


def wavelet_band_energy(power, frequencies, low, high):
    f = np.asarray(frequencies)
    m = (f>=low)&(f<=high)
    return np.asarray(power)[m].sum(axis=0)
