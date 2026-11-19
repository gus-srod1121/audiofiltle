import numpy as np
import sounddevice as sd

class AudioSample:
    SAMPLE_RATE = 48_000
    
    def __init__(self, frequency, duration=1.0, volume=0.1):
        time = np.arange(int(self.SAMPLE_RATE * duration)) / self.SAMPLE_RATE
        self.samples = (volume * np.sin(2 * np.pi * frequency * time)).astype(np.float32)

    
    def play(self):
        sd.play(self.samples, samplerate=self.SAMPLE_RATE, blocking=True)