# Digital Signal Processing Lab

[![CI](https://github.com/jlmendez/digital-signal-processing-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/jlmendez/digital-signal-processing-lab/actions/workflows/ci.yml)

A practical DSP portfolio organized as a small reusable toolkit for **signal generation, noise/SNR analysis, Fourier methods, wavelets, digital filtering and time-frequency analysis**, with telecommunications and geoscience applications.

## Signal-processing map

```mermaid
flowchart LR
    A[Synthetic / measured signal] --> B[Signal models]
    B --> C[Noise models]
    C --> D[SNR / RMS]
    B --> E[FFT / spectrum]
    B --> F[STFT / spectrogram]
    B --> G[CWT / wavelets]
    B --> H[Filter design]
    H --> I[Butterworth / notch / filter bank]
    E --> J[Frequency-domain interpretation]
    F --> K[Time-frequency interpretation]
    G --> K
    D --> L[Communications metrics]
```

## What this demonstrates

- white, pink and brown noise synthesis;
- RMS and signal-to-noise ratio calculations;
- FFT-based spectral decomposition;
- STFT and spectrogram resolution experiments;
- continuous wavelet transform helpers;
- Butterworth, notch and reusable filter-bank design;
- synthetic waveform generation;
- communications-oriented numerical helpers;
- clean separation of methods into small inspectable modules.

## Numerical validation

The test suite checks mathematical properties rather than only importing modules.

| Check | Expected behavior |
|---|---|
| RMS of a unit-amplitude sine | approximately `1/sqrt(2)` |
| Equal signal/noise RMS | SNR approximately `0 dB` |
| Colored-noise generator | finite output with standard deviation near `1` |
| CI | executes these checks on every push / pull request |

## Repository structure

```text
.
├── notebooks/
│   ├── README.md
│   └── dsp_workbench.ipynb
├── src/
│   ├── communications.py
│   ├── filter_bank.py
│   ├── filter_design.py
│   ├── fourier_tools.py
│   ├── fourier_wavelets.py
│   ├── noise_models.py
│   ├── noise_snr.py
│   ├── signals.py
│   ├── spectrograms.py
│   └── wavelet_tools.py
├── tests/
│   └── test_signal_quality.py
├── .github/workflows/
│   └── ci.yml
└── requirements.txt
```

## Run

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python src/noise_snr.py
python src/fourier_wavelets.py
python src/filter_design.py
python src/spectrograms.py
```

Run the automated checks with:

```bash
pip install pytest
pytest -q
```

The examples generate their own synthetic signals, so no external dataset is required. The modular structure makes the numerical methods easy to inspect, test, combine and extend into application-specific workflows.
