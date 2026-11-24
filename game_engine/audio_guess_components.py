from dataclasses import dataclass
from pathlib import Path

from audio import AudioFilter

@dataclass
class GameGuessComponents:
    original_sound: Path | str | None = None
    pass_filter_type: AudioFilter.PassFilter | str | None = None
    cutoff_frequency: int | None = None
    convolution_sound: Path | str | None = None