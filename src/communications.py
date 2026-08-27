"""Communication-theory helpers: thermal noise, Shannon capacity and BPSK BER."""
from __future__ import annotations

import math
import numpy as np
from scipy.special import erfc

BOLTZMANN = 1.380649e-23


def thermal_noise_power(bandwidth_hz: float, temperature_k: float = 290.0) -> float:
    return BOLTZMANN*temperature_k*bandwidth_hz


def thermal_noise_dbm(bandwidth_hz: float, temperature_k: float = 290.0) -> float:
    watts = thermal_noise_power(bandwidth_hz, temperature_k)
    return 10*math.log10(watts/1e-3)


def shannon_capacity(bandwidth_hz: float, snr_db: float) -> float:
    return bandwidth_hz*np.log2(1+10**(snr_db/10))


def bpsk_ber(ebn0_db):
    ebn0 = 10**(np.asarray(ebn0_db,float)/10)
    return .5*erfc(np.sqrt(ebn0))
