from enum import StrEnum, auto, Enum
from pathlib import Path

import numpy as np
import scipy.signal as signal
from .audio_sample import AudioSample
from assets import Assets


class AudioFilter:
    PASS_FILTER_ORDER = 5
    PITCH_WINDOW_SIZE = 2048

    class PassFilter(StrEnum):
        LOW_PASS = "low"
        HIGH_PASS = "high"

    class NoiseTypes(Enum):
        WHITE = auto()
        PINK = auto()

    class ConvolutionPreset(StrEnum):
        FART_REVERB_NOISE = Assets.Convolution.FART_REVERB_NOISE
        FADING_SCREAM_RESPONSE = Assets.Convolution.FADING_SCREAM_RESPONSE
        LONG_DETUNED_SPACE_RESPONSE = Assets.Convolution.LONG_DETUNED_SPACE_RESPONSE
        LARGE_SPRING_REVERB_RESPONSE = Assets.Convolution.LARGE_SPRING_REVERB_RESPONSE
        STONE_WALL_BEDROOM_RESPONSE = Assets.Convolution.STONE_WALL_BEDROOM_RESPONSE
        VINTAGE_PAD_RESPONSE = Assets.Convolution.VINTAGE_PAD_RESPONSE


    @staticmethod
    def apply_pass_filter(audio_sample: AudioSample, filter_type: PassFilter | str, cutoff_freq: int) -> AudioSample:
        if (cutoff_freq <= 0):
            raise ValueError("Cutoff frequency must be greater than 0")
        sos = signal.butter(
            N=AudioFilter.PASS_FILTER_ORDER,
            Wn=cutoff_freq,
            fs=audio_sample.sample_rate,
            btype=filter_type,
            output="sos",
        )
        filtered_data = signal.sosfilt(sos, audio_sample.samples).astype(np.float32)
        return AudioSample(filtered_data, audio_sample.sample_rate, volume=1)

    @staticmethod
    def apply_convolution(audio_sample: AudioSample, convolution_filter: ConvolutionPreset | Path | str) -> AudioSample:
        convolution_audio_sample = AudioSample.from_file(
            convolution_filter,
            sample_rate=audio_sample.sample_rate,
            max_duration=audio_sample.duration,
            volume=1,
        )
        convoluted_sample = signal.fftconvolve(audio_sample.samples, convolution_audio_sample.samples, mode="same")
        return AudioSample(convoluted_sample, audio_sample.sample_rate, volume=1).normalize()

    @staticmethod
    def add_noise(audio_sample: AudioSample, noise_level: float,
                  noise_type: NoiseTypes = NoiseTypes.WHITE) -> AudioSample:
        """Adds noise to the sample. noise_level is the noise RMS as a fraction of the sample's RMS."""
        samples = audio_sample.samples
        noise = np.random.standard_normal(len(samples))

        if noise_type == AudioFilter.NoiseTypes.PINK:
            # Shape white noise so power falls off as 1/f (amplitude as 1/sqrt(f)).
            spectrum = np.fft.rfft(noise)
            freqs = np.fft.rfftfreq(len(noise))
            freqs[0] = freqs[1] if len(freqs) > 1 else 1
            noise = np.fft.irfft(spectrum / np.sqrt(freqs), n=len(noise))

        noise_rms = np.sqrt(np.mean(noise ** 2))
        signal_rms = np.sqrt(np.mean(samples ** 2))
        if noise_rms > 0:
            noise = noise / noise_rms * signal_rms * noise_level

        noisy_data = (samples + noise).astype(np.float32)
        return AudioSample(noisy_data, audio_sample.sample_rate, volume=1)

    @staticmethod
    def change_pitch(audio_sample: AudioSample, semitones: float) -> AudioSample:
        """Shifts the pitch by the given number of semitones while keeping the original duration."""
        samples = audio_sample.samples
        pitch_ratio = 2 ** (semitones / 12)
        if pitch_ratio == 1 or len(samples) == 0:
            return audio_sample.copy()

        # Phase vocoder time-stretch by pitch_ratio, then resample back to the original length.
        nperseg = AudioFilter.PITCH_WINDOW_SIZE
        hop = nperseg // 4
        noverlap = nperseg - hop
        _, _, stft = signal.stft(samples, fs=audio_sample.sample_rate, nperseg=nperseg, noverlap=noverlap)

        # Reading source frames at 1/pitch_ratio speed makes the output pitch_ratio times longer.
        step = 1 / pitch_ratio
        positions = np.arange(0, stft.shape[1] - 1, step)
        expected_phase_advance = 2 * np.pi * hop * np.fft.rfftfreq(nperseg)
        phase = np.angle(stft[:, 0])
        stretched = np.zeros((stft.shape[0], len(positions)), dtype=np.complex128)

        for i, position in enumerate(positions):
            frame = int(position)
            frac = position - frame
            magnitude = (1 - frac) * np.abs(stft[:, frame]) + frac * np.abs(stft[:, frame + 1])
            stretched[:, i] = magnitude * np.exp(1j * phase)
            delta = np.angle(stft[:, frame + 1]) - np.angle(stft[:, frame]) - expected_phase_advance
            delta -= 2 * np.pi * np.round(delta / (2 * np.pi))
            phase += expected_phase_advance + delta

        _, stretched_data = signal.istft(stretched, fs=audio_sample.sample_rate, nperseg=nperseg, noverlap=noverlap)
        shifted_data = signal.resample(stretched_data, len(samples)).astype(np.float32)
        return AudioSample(shifted_data, audio_sample.sample_rate, volume=1)
