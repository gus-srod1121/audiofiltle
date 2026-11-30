"""Difficulty configurations and presets for the game"""

from dataclasses import dataclass


@dataclass
class GameDifficulty:
    """A configuration of flags for a difficulty level. Flags not enabled will be ignored during submission.

    Attributes:
        label: The name of the difficulty level
        allow_pass_filter: Whether the pass filter is allowed
        allow_guessing_cutoff: Whether the guessing cutoff is allowed
        allow_convolution: Whether convolution is allowed
        allow_pitch_shifts: Whether pitch shifts are allowed
    """
    label: str
    allow_pass_filter: bool = True
    allow_guessing_cutoff: bool = True
    allow_convolution: bool = True
    allow_pitch_shifts: bool = True


@dataclass(frozen=True)
class _DifficultyPresets:
    """
    Contains the difficulty presets
    """
    BABY_EASY: GameDifficulty
    EASY: GameDifficulty
    MEDIUM: GameDifficulty
    HARD: GameDifficulty
    REALLY_HARD: GameDifficulty
    IMPOSSIBLE: GameDifficulty

    def get_difficulties(self):
        return (
            self.BABY_EASY,
            self.EASY,
            self.MEDIUM,
            self.HARD,
            self.REALLY_HARD,
            self.IMPOSSIBLE,
        )


DIFFICULTY_PRESETS = _DifficultyPresets(
    BABY_EASY=GameDifficulty(
        label="Baby Easy (Pass Filter only)",
        allow_pass_filter=True,
        allow_guessing_cutoff=False,
        allow_convolution=False,
        allow_pitch_shifts=False,
    ),
    EASY=GameDifficulty(
        label="Easy (Pass Filter + Cutoff Freq)",
        allow_pass_filter=True,
        allow_guessing_cutoff=True,
        allow_convolution=False,
        allow_pitch_shifts=False,
    ),
    MEDIUM=GameDifficulty(
        label="Medium (Pass Filter + Convolution)",
        allow_pass_filter=True,
        allow_guessing_cutoff=False,
        allow_convolution=True,
        allow_pitch_shifts=False,
    ),
    HARD=GameDifficulty(
        label="Hard (Pass Filter + Cutoff Freq + Convolution)",
        allow_pass_filter=True,
        allow_guessing_cutoff=True,
        allow_convolution=True,
        allow_pitch_shifts=False,
    ),
    REALLY_HARD=GameDifficulty(
        label="Really Hard (Pass Filter + Convolution + Pitch Shift)",
        allow_pass_filter=True,
        allow_guessing_cutoff=False,
        allow_convolution=True,
        allow_pitch_shifts=True,
    ),
    IMPOSSIBLE=GameDifficulty(
        label="IMPOSSIBLE (Pass Filter + Cutoff Freq + Convolution + Pitch Shift - ALL ENABLED)",
        allow_pass_filter=True,
        allow_guessing_cutoff=True,
        allow_convolution=True,
        allow_pitch_shifts=True,
    ),
)