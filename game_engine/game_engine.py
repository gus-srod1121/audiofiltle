import random

from assets import Assets
from .audio_guess_components import GameGuessComponents
from audio import AudioFilter


class GameEngine:
    MAX_ATTEMPTS = 2
    CLIP_DURATION = 5.0
    RAND_CUTOFF_FREQ_RANGE = [110, 12_000]

    def __init__(self):
        self.is_running = True
        self.attempts_left = 0
        self.won = False
        self.status = "N/A"
        # Nuked the rest

        self.target_audio = GameGuessComponents(None, None, None, None)

    @staticmethod
    def get_original_sound_options():
        return list(Assets.OriginalSounds)

    @staticmethod
    def get_convolution_options():
        return list(Assets.Convolution)

    def start_game(self):
        self.is_running = True

    def generate_random_game_audio(self):
        random_sound_choice = random.choice(self.get_original_sound_options())
        random_pass_filter = random.choice(list(AudioFilter.PassFilter))
        random_cutoff_frequency = random.randint(self.RAND_CUTOFF_FREQ_RANGE[0], self.RAND_CUTOFF_FREQ_RANGE[1])
        random_convolution_choice = random.choice(self.get_convolution_options())

        self.target_audio = GameGuessComponents(random_sound_choice, random_pass_filter, random_cutoff_frequency, random_convolution_choice)
