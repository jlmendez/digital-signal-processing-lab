# Digital Signal Processing Lab

A practical DSP portfolio covering noise and SNR, Fourier analysis, wavelets, digital filter design, and time-frequency methods with telecommunications and geoscience applications.

## Highlights

- White, pink, and brown noise generation
- RMS and SNR calculations
- FFT spectral analysis
- STFT and continuous wavelet transforms
- Butterworth band-pass and notch filter design
- Spectrogram time-frequency resolution experiments

## Tech stack

Python · NumPy · SciPy · PyWavelets · digital signal processing

## Repository structure

- `src/noise_snr.py` — noise generation and SNR utilities
- `src/fourier_wavelets.py` — FFT, STFT, and CWT examples
- `src/filter_design.py` — Butterworth and notch filter design
- `src/spectrograms.py` — time-frequency resolution experiments
- `requirements.txt` — Python dependencies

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

The examples generate their own synthetic signals, so no external dataset is required.

## Portfolio context

This repository distills a larger collection of signal-processing experiments into small, reusable Python modules that make the underlying numerical methods easy to inspect and extend.
