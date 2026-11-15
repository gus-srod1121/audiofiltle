import random

class Engine:
    FREQ_RANGE = [200, 20_000]

    MAX_ATTEMPTS = 5
    WIN_MARGIN = 500

    is_running = False

    target_freq = 0
    attempt_left = 0

    def start_game(self):
        """Starts the game with a random target frequency"""
        self.is_running = True

        self.generate_secret_freq(self.FREQ_RANGE[0], self.FREQ_RANGE[1])
        self.attempt_left = 0

    """
    """
    def stop_game(self):
        """Stops the game"""
        self.is_running = False
        self.attempt_left = 0

    def reset_game(self):
        """Resets the game"""
        self.stop_game()
        self.start_game()

    def check_guess(self, guess, secret_value):
        dist = abs(secret_value - guess)
        if dist < self.WIN_MARGIN:
            return Evaluation.CORRECT
        elif dist < self.WIN_MARGIN * 4:
            return Evaluation.CLOSE
        else:
            return Evaluation.WRONG

    def generate_secret_freq(self, min_freq, max_freq, step = 100):
        self.target_freq = random.randrange(min_freq, max_freq, step)

    def guess(self, guess):
        if (self.is_running):
            raise RuntimeError("There is no game running")

        self.attempt_left += 1
        return self.check_guess(guess, self.target_freq)

    def attempts_remaining(self):
        if (self.attempt_left < self.MAX_ATTEMPTS):
            self.stop_game
            return False

class Evaluation:
    CORRECT = 0,
    CLOSE = 1,
    WRONG = 2