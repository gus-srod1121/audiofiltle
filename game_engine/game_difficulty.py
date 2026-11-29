from dataclasses import dataclass


@dataclass
class GameDifficulty:
    def __init__(self, pf = True, fc = True, cv = True, ps = True):
        self.allow_pass_filter = pf
        self.allow_guessing_cutoff = fc
        self.allow_convolution = cv
        self.allow_pitch_shifts = ps

DIFFICULTY_PRESETS = [
    (
        "Easy (Pass Filter only)",
        GameDifficulty(
            pf=True,
            fc=False,
            cv=False,
            ps=False,
        ),
    ),
    (
        "Medium (Pass Filter + Convolution)",
        GameDifficulty(
            pf=True,
            fc=False,
            cv=True,
            ps=False,
        ),
    ),
    (
        "Hard (Pass Filter + Cutoff Freq + Convolution)",
        GameDifficulty(
            pf=True,
            fc=True,
            cv=True,
            ps=False,
        ),
    ),
    (
        "Really Hard (Pass Filter + Convolution + Pitch Shift)",
        GameDifficulty(
            pf=True,
            fc=False,
            cv=True,
            ps=True,
        ),
    ),
    (
        "IMPOSSIBLE (Pass Filter + Cutoff Freq + Convolution + Pitch Shift - ALL ENABLED)",
        GameDifficulty(
            pf=True,
            fc=True,
            cv=True,
            ps=True,
        ),
    ),
]