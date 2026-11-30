from . import game_difficulty
from .game_guess_components import GameGuessComponents
from .game_difficulty import GameDifficulty, DIFFICULTY_PRESETS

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

    PITCH_SEMITONE_RANGE = range(-12, 13)
    PITCH_TOLERANCE = 4

    DEFAULT_DIFFICULTY = DIFFICULTY_PRESETS.MEDIUM
    DEFAULT_CUTOFF_FREQ = 880

    def __init__(self, difficulty: GameDifficulty | None = None):
        self.target_audio_sample = None
        self.is_running = False
        self.status = "N/A"

        self.attempts_left = 0
        self.won = False

        self.target_audio_components = GameGuessComponents()
        self.difficulty = difficulty or GameEngine.DEFAULT_DIFFICULTY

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

    @staticmethod
    def get_pitch_range():
        return GameEngine.PITCH_SEMITONE_RANGE

    # endregion

    # region Setters
    def set_difficulty(self, difficulty: GameDifficulty):
        """Sets the difficulty of the game"""
        self.difficulty = difficulty

    # endregion

    def generate_random_target_game_audio(self):
        random_sound_choice = random.choice(self.get_original_sound_options())

        if self.difficulty.allow_pass_filter:
            random_pass_filter = random.choice(self.get_pass_filter_options())
            if random_pass_filter is not None:
                if self.difficulty.allow_guessing_cutoff:
                    random_cutoff_frequency = random.randrange(
                        self.RAND_CUTOFF_FREQ_RANGE[0],
                        self.RAND_CUTOFF_FREQ_RANGE[1],
                        self.CUTOFF_FREQ_STEP,
                    )
                else:
                    random_cutoff_frequency = self.DEFAULT_CUTOFF_FREQ
            else:
                random_cutoff_frequency = None
        else:
            random_pass_filter = None
            random_cutoff_frequency = None

        if self.difficulty.allow_convolution:
            random_convolution_choice = random.choice(self.get_convolution_options())
        else:
            random_convolution_choice = None

        if self.difficulty.allow_pitch_shifts and random.randint(0, 2) != 0:  # 33% No pitch shift bc it's really hard
            random_pitch = random.randrange(
                self.PITCH_SEMITONE_RANGE.start,
                self.PITCH_SEMITONE_RANGE.stop,
            )
        else:
            random_pitch = 0

        self.target_audio_components = GameGuessComponents(
            original_sound_path=random_sound_choice,
            pass_filter_type=random_pass_filter,
            cutoff_frequency=random_cutoff_frequency,
            convolution_sound_path=random_convolution_choice,
            pitch_semitones=random_pitch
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
                           volume: float = 1.0) -> AudioSample:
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
                components.cutoff_frequency if components.cutoff_frequency is not None else GameEngine.DEFAULT_CUTOFF_FREQ,
            )

        if components.convolution_sound_path is not None:
            sample = AudioFilter.apply_convolution(
                sample,
                convolution_filter=components.convolution_sound_path,
            )

        if components.pitch_semitones is not None:
            sample = AudioFilter.change_pitch(sample, components.pitch_semitones)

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

        # Match original sound
        sound_match = guess.original_sound_path == self.target_audio_components.original_sound_path

        # Match pass filter
        if self.difficulty.allow_pass_filter:
            pass_filter_match = guess.pass_filter_type == self.target_audio_components.pass_filter_type
        else:
            pass_filter_match = True

        # Match cutoff frequency
        if not self.difficulty.allow_pass_filter or not self.difficulty.allow_guessing_cutoff:
            cutoff_frequency_match = True
        elif self.target_audio_components.cutoff_frequency is not None:
            if guess.cutoff_frequency is not None:
                target_freq = self.target_audio_components.cutoff_frequency
                min_allowed_fc = target_freq * 0.5
                max_allowed_fc = target_freq * 2.0
                cutoff_frequency_match = min_allowed_fc <= guess.cutoff_frequency <= max_allowed_fc
            else:
                cutoff_frequency_match = False
        else:
            cutoff_frequency_match = True

        # Match convolution
        if self.difficulty.allow_convolution:
            convolution_match = guess.convolution_sound_path == self.target_audio_components.convolution_sound_path
        else:
            convolution_match = True

        # Match pitch
        if self.difficulty.allow_pitch_shifts:
            target_pitch = self.target_audio_components.pitch_semitones
            pitch_match = abs(guess.pitch_semitones - target_pitch) <= self.PITCH_TOLERANCE
        else:
            pitch_match = True

        all_match = (
                sound_match
                and pass_filter_match
                and cutoff_frequency_match
                and convolution_match
                and pitch_match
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
                "convolution_sound_path": convolution_match,
                "pitch_semitones": pitch_match,
            },
            "target": self.target_audio_components
        }
