import numpy as np
import miniaudio
import sounddevice as sd


class AudioSample:
    DEFAULT_SAMPLE_RATE = 48_000

    def __init__(self, samples: np.ndarray | None = None, sample_rate=DEFAULT_SAMPLE_RATE, volume=0.5):
        """Creates a new AudioSample object."""
        self.sample_rate = sample_rate
        self.volume = volume

        if samples is not None and len(samples) > 0:
            self.samples = samples * volume
        else:
            self.samples = np.array([], dtype=np.float32)

        self.duration = len(self.samples) / self.sample_rate if self.sample_rate > 0 else 0.0

    def normalize(self):
        sample_min = min(self.samples)
        sample_max = max(self.samples)
        sample_range = sample_max - sample_min

        normalambda = lambda x: (x - sample_min) / sample_range * 2 - 1
        self.samples = np.fromiter(map(normalambda, self.samples), dtype=np.float32)
        return self

    @classmethod
    def from_file(cls, filepath, max_duration, volume=1, sample_rate=DEFAULT_SAMPLE_RATE, offset: float = 0.0):
        """Creates an AudioSample object from a file."""
        decoded_audio = miniaudio.decode_file(
            filename=filepath,
            output_format=miniaudio.SampleFormat.FLOAT32,
            sample_rate=sample_rate,
            nchannels=1,
        )
        samples = np.frombuffer(decoded_audio.samples, dtype=np.float32)
        start_sample = int(sample_rate * offset)
        end_sample = int(sample_rate * max_duration) + start_sample
        return cls(
            samples[start_sample:end_sample],
            volume=volume,
            sample_rate=sample_rate,
        )

    def copy(self):
        clone = AudioSample(
            samples=self.samples.copy(),
            sample_rate=self.sample_rate,
            volume=1,
        )
        return clone

    def play(self, blocking=True):
        sd.play(self.samples, samplerate=self.sample_rate, blocking=blocking)