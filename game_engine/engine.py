import random

class Engine:
    FREQ_RANGE = [200, 20_000]
    MAX_ATTEMPTS = 5
    WIN_MARGIN = 500

    def __init__(self):        
        self.is_running = False

        self.target_freq = 0
        self.attempts_left = 0

        self.won = False
        self.status = "IN_PROGRESS"

    def start_game(self):
        """Starts the game with a random target frequency"""
        self.is_running = True

        self.target_freq = self.generate_random_freq(self.FREQ_RANGE[0], self.FREQ_RANGE[1])
        self.attempts_left = self.MAX_ATTEMPTS

    """
    """
    def stop_game(self):
        """Stops the game"""
        self.is_running = False
        self.attempts_left = 0
        self.won = False
        self.status = "N/A"

    def reset_game(self):
        """Resets the game"""
        self.stop_game()
        self.start_game()

    def check_guess(self, guess, secret_value):
        diff = secret_value - guess
        if abs(diff) <= self.WIN_MARGIN:
            self.status = "CORRECT"
            self.won = True
        elif diff > 0:
            self.status = "TOO_LOW"
        else:
            self.status = "TOO_HIGH"
            return self.status

    def generate_random_freq(self, min_freq, max_freq, step = 100):
        return random.randrange(min_freq, max_freq, step)

    def guess(self, guess):
        if (not self.is_running):
            raise RuntimeError("There is no game running")

        self.attempts_left -= 1
        status = self.check_guess(guess, self.target_freq)

        if self.attempts_left < 1 and not self.won:
            self.stop_game()

    # GETTERS
    def get_attempts_left(self):
        return self.attempts_left