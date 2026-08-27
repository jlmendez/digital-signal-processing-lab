"""Synthetic deterministic and non-stationary signals for DSP experiments."""
from __future__ import annotations

import numpy as np
from scipy.signal import chirp


def multitone(fs=1000.0, seconds=2.0, components=((50,1.0),(120,.55),(240,.25))):
    t = np.arange(int(fs*seconds))/fs
    x = sum(amplitude*np.sin(2*np.pi*frequency*t) for frequency, amplitude in components)
    return t, np.asarray(x)


def chirp_signal(fs=1000.0, seconds=4.0, f0=20.0, f1=350.0):
    t = np.arange(int(fs*seconds))/fs
    return t, chirp(t, f0=f0, f1=f1, t1=seconds, method='linear')


def amplitude_modulated(fs=2000.0, seconds=2.0, carrier=250.0, message=12.0, depth=.65):
    t = np.arange(int(fs*seconds))/fs
    envelope = 1 + depth*np.sin(2*np.pi*message*t)
    return t, envelope*np.cos(2*np.pi*carrier*t)
