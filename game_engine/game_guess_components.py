from dataclasses import dataclass
from pathlib import Path

from audio import AudioFilter

@dataclass
class GameGuessComponents:
    original_sound_path: Path | str | None = None
    pass_filter_type: AudioFilter.PassFilter | str | None = None
    cutoff_frequency: int = 0
    convolution_sound_path: AudioFilter.ConvolutionPreset | Path | str | None = None

    def __str__(self):
        return f"Original Sound: {self.original_sound_path}\nPass Filter Type: {self.pass_filter_type}\nCutoff Frequency: {self.cutoff_frequency}\nConvolution Sound: {self.convolution_sound_path}"