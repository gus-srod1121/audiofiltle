from enum import Enum, auto
import numpy as np
import scipy.signal as signal
from .audio_sample import AudioSample


class AudioFilter:
    PASS_FILTER_ORDER = 5

    class PassFilters(Enum):
        LOW_PASS = "low"
        HIGH_PASS = "high"

    @staticmethod
    def apply_pass_filter(audio_sample: AudioSample, cutoff_freq, filter_type: PassFilters) -> AudioSample:
        sos = signal.butter(
            N=AudioFilter.PASS_FILTER_ORDER,
            Wn=cutoff_freq,
            fs=audio_sample.sample_rate,
            btype=filter_type.value,
            output="sos",
        )
        filtered_data = signal.sosfilt(sos, audio_sample.samples).astype(np.float32)
        return AudioSample(filtered_data, audio_sample.sample_rate, volume=1)
