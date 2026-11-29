from dataclasses import dataclass
from pathlib import Path

from audio import AudioFilter

@dataclass
class GameGuessComponents:
    original_sound_path: Path | str | None = None
    pass_filter_type: AudioFilter.PassFilter | str | None = None
    cutoff_frequency: int | None = 0
    convolution_sound_path: AudioFilter.ConvolutionPreset | Path | str | None = None
    pitch_semitones: int = 0

    @staticmethod
    def from_dict(data: dict) -> "GameGuessComponents":
        return GameGuessComponents(
            original_sound_path=data.get("original_sound_path"),
            pass_filter_type=data.get("pass_filter_type"),
            cutoff_frequency=data.get("cutoff_frequency"),
            convolution_sound_path=data.get("convolution_sound_path"),
        )

    def __str__(self):
        return (
            f"Original Sound: {self.original_sound_path}\n"
            f"Pass Filter Type: {self.pass_filter_type}\n"
            f"Cutoff Frequency: {self.cutoff_frequency}\n"
            f"Convolution Sound: {self.convolution_sound_path}\n"
            f"Pitch Semitones: {self.pitch_semitones}"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, GameGuessComponents):
            return NotImplemented

        return (
            self.original_sound_path == other.original_sound_path
            and self.pass_filter_type == other.pass_filter_type
            and self.cutoff_frequency == other.cutoff_frequency
            and self.convolution_sound_path == other.convolution_sound_path
        )
