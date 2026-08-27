"""Reusable IIR/FIR/notch filter-bank designs."""
from __future__ import annotations

import numpy as np
from scipy.signal import butter, filtfilt, firwin, iirnotch, sosfiltfilt


def butter_filter(signal, fs: float, cutoff, btype='lowpass', order=4):
    sos = butter(order, cutoff, btype=btype, fs=fs, output='sos')
    return sosfiltfilt(sos, np.asarray(signal,float))


def fir_filter(signal, fs: float, cutoff, btype='lowpass', taps=101):
    pass_zero = {'lowpass':True,'highpass':False,'bandpass':False,'bandstop':True}[btype]
    coeff = firwin(taps, cutoff, fs=fs, pass_zero=pass_zero)
    return filtfilt(coeff, [1.0], np.asarray(signal,float))


def notch_filter(signal, fs: float, frequency=60.0, quality=30.0):
    b,a = iirnotch(frequency, quality, fs)
    return filtfilt(b,a,np.asarray(signal,float))
