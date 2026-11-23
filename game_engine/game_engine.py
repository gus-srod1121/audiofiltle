import random

from game_engine import audio_guess_components


class GameEngine:
    MAX_ATTEMPTS = 2
    CLIP_DURATION = 5.0

    def __init__(self):
        self.is_running = True
        self.attempts_left = 0
        self.won = False
        self.status = "N/A"
        # Nuked the rest

        self.target_audio = audio_guess_components

    @staticmethod
    def get_original_sound_options():
        pass

    def start_game(self):
        self.is_running = True

    def generate_random_game_audio(self):
        pass
