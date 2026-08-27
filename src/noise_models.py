"""White, pink, brown and impulsive noise plus target-SNR mixing."""
from __future__ import annotations

import numpy as np


def white_noise(n, seed=42):
    return np.random.default_rng(seed).normal(size=n)


def brown_noise(n, seed=42):
    x = np.cumsum(white_noise(n, seed))
    return (x - x.mean()) / (x.std() or 1.0)


def pink_noise(n, seed=42):
    rng = np.random.default_rng(seed)
    spectrum = np.fft.rfft(rng.normal(size=n))
    f = np.fft.rfftfreq(n)
    scale = np.ones_like(f)
    scale[1:] = 1/np.sqrt(f[1:])
    x = np.fft.irfft(spectrum*scale, n=n)
    return (x - x.mean())/(x.std() or 1.0)


def impulsive_noise(n, probability=.005, amplitude=8.0, seed=42):
    rng = np.random.default_rng(seed)
    x = rng.normal(0,.08,n)
    mask = rng.random(n) < probability
    x[mask] += rng.choice([-1,1], mask.sum())*amplitude
    return x


def add_noise_at_snr(signal, noise, snr_db: float):
    s = np.asarray(signal,float); n = np.asarray(noise,float)
    n = n[:len(s)]
    ps = np.mean(s**2); pn = np.mean(n**2) or 1.0
    target_pn = ps/(10**(snr_db/10))
    return s + n*np.sqrt(target_pn/pn)
