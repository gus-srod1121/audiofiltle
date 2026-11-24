from enum import StrEnum, auto
from pathlib import Path

import numpy as np
import scipy.signal as signal
from .audio_sample import AudioSample
from assets import Assets


class AudioFilter:
    PASS_FILTER_ORDER = 5

    class PassFilter(StrEnum):
        LOW_PASS = "low"
        HIGH_PASS = "high"

    class ConvolutionPreset(StrEnum):
        ECHO_FART = Assets.Convolution.FART_REVERB_NOISE
        LEGO_YODA_DEATH = Assets.Convolution.LEGO_YODA_DEATH
        FADING_SCREAM = Assets.Convolution.FADING_SCREAM
        LONG_BRAIN_FART = Assets.Convolution.LONG_BRAIN_FART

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
