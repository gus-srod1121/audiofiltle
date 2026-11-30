from .game_guess_components import GameGuessComponents

import random
from enum import Enum
from assets import Assets
from audio import AudioSample, AudioFilter


class GameStatus(Enum):
    IN_PROGRESS = 0
    WON = 1
    LOST = 2


class GameEngine:
    MAX_ATTEMPTS = 2
    CLIP_DURATION = 5.0

    RAND_CUTOFF_FREQ_RANGE = [220, 4_000]
    CUTOFF_FREQ_STEP = 110

    def __init__(self):
        self.target_audio_sample = None
        self.is_running = False
        self.status = "N/A"

        self.attempts_left = 0
        self.won = False

        self.target_audio_components = GameGuessComponents()

    # region Getters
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

    # endregion

    def generate_random_target_game_audio(self):
        random_sound_choice = random.choice(self.get_original_sound_options())
        random_pass_filter = random.choice(self.get_pass_filter_options())
        if random_pass_filter is not None:
            random_cutoff_frequency = random.randrange(
                self.RAND_CUTOFF_FREQ_RANGE[0],
                self.RAND_CUTOFF_FREQ_RANGE[1] + self.CUTOFF_FREQ_STEP,
                self.CUTOFF_FREQ_STEP
            )
        else:
            random_cutoff_frequency = None

        random_convolution_choice = random.choice(self.get_convolution_options())

        self.target_audio_components = GameGuessComponents(
            original_sound_path=random_sound_choice,
            pass_filter_type=random_pass_filter,
            cutoff_frequency=random_cutoff_frequency,
            convolution_sound_path=random_convolution_choice
        )
        return self.target_audio_components

    def play_target_audio(self):
        if self.target_audio_sample is not None:
            self.target_audio_sample.play(False)
        else:
            self.target_audio_sample = self.build_audio_sample(self.target_audio_components)
            self.play_target_audio()

    @staticmethod
    def build_audio_sample(components: GameGuessComponents, duration: float = CLIP_DURATION, offset: float = 0.0,
                           volume: float = 0.5) -> AudioSample:
        try:
            sample = AudioSample.from_file(
                filepath=components.original_sound_path,
                max_duration=duration,
                volume=volume,
                offset=offset,
            )
        except FileNotFoundError:
            print(f"File not found: {components.original_sound_path}")
            raise FileNotFoundError(f"File not found: {components.original_sound_path}")
        except RuntimeError:
            print(f"Error processing file audio sample: {components.original_sound_path}")
            raise RuntimeError(f"Error processing file: {components.original_sound_path}")

        if components.pass_filter_type is not None:
            sample = AudioFilter.apply_pass_filter(
                sample,
                components.pass_filter_type,
                components.cutoff_frequency,
            )

        if components.convolution_sound_path is not None:
            sample = AudioFilter.apply_convolution(
                sample,
                convolution_filter=components.convolution_sound_path,
            )

        return sample

    @staticmethod
    def play_audio_sample(sample: AudioSample):
        if sample is not None:
            sample.play(False)

    def start_game(self):
        self.is_running = True
        self.attempts_left = self.MAX_ATTEMPTS
        self.won = False
        self.status = GameStatus.IN_PROGRESS

        self.generate_random_target_game_audio()
        self.target_audio_sample = self.build_audio_sample(self.target_audio_components)

    def stop_game(self):
        self.is_running = False
        if self.status == GameStatus.IN_PROGRESS:
            self.status = GameStatus.WON if self.won else GameStatus.LOST

    def reset_game(self):
        self.stop_game()
        self.start_game()

    def cheat_win(self):
        """Straight up submits the target audio"""
        self.submit_guess(self.target_audio_components)

    def submit_guess(self, guess: GameGuessComponents):
        if not self.is_running:
            print("Warning: Submitting guess when game is not running")

        self.attempts_left -= 1

        sound_match = guess.original_sound_path == self.target_audio_components.original_sound_path
        pass_filter_match = guess.pass_filter_type == self.target_audio_components.pass_filter_type

        if self.target_audio_components.cutoff_frequency is not None:
            if guess.cutoff_frequency is not None:
                target_freq = self.target_audio_components.cutoff_frequency
                min_allowed_fc = target_freq * 0.5
                max_allowed_fc = target_freq * 2.0
                cutoff_frequency_match = min_allowed_fc <= guess.cutoff_frequency <= max_allowed_fc
            else:
                cutoff_frequency_match = False
        else:
            cutoff_frequency_match = True

        convolution_match = guess.convolution_sound_path == self.target_audio_components.convolution_sound_path

        all_match = (
                sound_match
                and pass_filter_match
                and cutoff_frequency_match
                and convolution_match
        )

        if all_match:
            self.won = True
            self.status = GameStatus.WON
            self.stop_game()
        elif self.attempts_left < 1:
            self.status = GameStatus.LOST
            self.stop_game()

        return {
            "status": self.status,
            "won": self.won,
            "attempts_left": self.attempts_left,
            "checks": {
                "original_sound_path": sound_match,
                "pass_filter_type": pass_filter_match,
                "cutoff_frequency": cutoff_frequency_match,
                "convolution_sound_path": convolution_match
            },
            "target": self.target_audio_components
        }
