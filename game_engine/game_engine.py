from game_guess_components import GameGuessComponents

import random
from enum import Enum
from assets import Assets
from audio import AudioSample, AudioFilter


class GameEngine:
    MAX_ATTEMPTS = 2
    CLIP_DURATION = 5.0

    RAND_CUTOFF_FREQ_RANGE = [110, 12_000]
    CUTOFF_FREQ_STEP = 110

    def __init__(self):
        self.is_running = False
        self.status = "N/A"

        self.attempts_left = 0
        self.won = False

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
        self.attempts_left = self.MAX_ATTEMPTS
        self.won = False
        self.status = GameStatus.IN_PROGRESS

        self.generate_random_target_game_audio()

    def generate_random_target_game_audio(self):
        random_sound_choice = random.choice(self.get_original_sound_options())
        random_pass_filter = random.choice(self.get_pass_filter_options())
        random_cutoff_frequency = random.randrange(
            self.RAND_CUTOFF_FREQ_RANGE[0],
            self.RAND_CUTOFF_FREQ_RANGE[1] + self.CUTOFF_FREQ_STEP,
            self.CUTOFF_FREQ_STEP
        )
        random_convolution_choice = random.choice(self.get_convolution_options())

        self.target_audio = GameGuessComponents(
            original_sound=random_sound_choice,
            pass_filter_type=random_pass_filter,
            cutoff_frequency=random_cutoff_frequency,
            convolution_sound=random_convolution_choice
        )
        return self.target_audio

    def build_audio_target_sample(self, components: GameGuessComponents, duration: float = CLIP_DURATION, offset: float = 0.0) -> AudioSample:
        try:
            sample = AudioSample.from_file(
                filepath=components.original_sound,
                max_duration=duration,
                volume = 0.5,
                offset = offset,
            )
        except FileNotFoundError:
            print(f"File not found: {components.original_sound}")
            raise FileNotFoundError(f"File not found: {components.original_sound}")
        except RuntimeError:
            print(f"Error processing file audio sample: {components.original_sound}")
            raise RuntimeError(f"Error processing file: {components.original_sound}")

        if components.convolution_sound is not None:
            AudioFilter.apply_convolution(
                sample,
                convolution_filter=components.convolution_sound,
            )

class GameStatus(Enum):
    IN_PROGRESS = 0
    WON = 1
    LOST = 2
