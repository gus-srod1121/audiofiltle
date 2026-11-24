import random
from game_guess_components import GameGuessComponents

from assets import Assets
from audio import AudioFilter


class GameEngine:
    MAX_ATTEMPTS = 2
    CLIP_DURATION = 5.0

    RAND_CUTOFF_FREQ_RANGE = [110, 12_000]
    CUTOFF_FREQ_STEP = 110



    def __init__(self):
        self.is_running = True
        self.attempts_left = 0
        self.won = False
        self.status = "N/A"
        # Nuked the rest

        self.target_audio = GameGuessComponents(None, None, None, None)

    @staticmethod
    def get_original_sound_options():
        """Gets a list of all possible original sounds."""
        return list(Assets.OriginalSounds)

    @staticmethod
    def get_pass_filter_options():
        """Gets a list of all possible pass filters."""
        return [None, *list(AudioFilter.PassFilter)]

    @staticmethod
    def get_convolution_options():
        """Gets a list of all possible convolution options."""
        return [None, *list(Assets.Convolution)]

    def start_game(self):
        self.is_running = True

    def generate_random_target_game_audio(self):
        random_sound_choice = random.choice(self.get_original_sound_options())
        random_pass_filter = random.choice(self.get_pass_filter_options())
        random_cutoff_frequency = random.randrange(self.RAND_CUTOFF_FREQ_RANGE[0], self.RAND_CUTOFF_FREQ_RANGE[1] + self.CUTOFF_FREQ_STEP, self.CUTOFF_FREQ_STEP)
        random_convolution_choice = random.choice(self.get_convolution_options())

        self.target_audio = GameGuessComponents(random_sound_choice, random_pass_filter, random_cutoff_frequency, random_convolution_choice)
