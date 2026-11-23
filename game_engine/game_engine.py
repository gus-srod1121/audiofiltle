import random

class GameEngine:
    MAX_ATTEMPTS = 2
    CLIP_DURATION = 5.0

    def __init__(self):
        self.is_running = True
        self.attempts_left = 0
        self.won = False
        self.status = "N/A"
        # Nuked the rest