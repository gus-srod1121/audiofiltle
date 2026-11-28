from dataclasses import dataclass


@dataclass
class GameDifficulty:
    def __init__(self, pf = True, cv = True, fc = True, ps = True):
        self.allow_pass_filter = pf
        self.allow_convolution = cv
        self.allow_guessing_cutoff = fc
        self.allow_pitch_shifts = ps