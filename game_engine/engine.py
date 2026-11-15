import random

class Engine:
    MAX_ATTEMPTS = 5
    CORRECT_PRECISION = 500
    CLOSE_PRECISION = 2000

    is_running = False

    secret_freq = 0
    attempt_count = 0

    def start_game(self):
        self.is_running = True
        self.generate_secret_freq()

    def stop_game(self):
        self.is_running = False

    def check_guess(self, guess, secret_value):
        dist = abs(secret_value - guess)
        if dist < self.CORRECT_PRECISION:
            return Evaluation.CORRECT
        elif dist < self.CLOSE_PRECISION:
            return Evaluation.CLOSE
        else:
            return Evaluation.WRONG

    def generate_secret_freq(self):
        self.secret_freq = random.randrange(200, 20000, step=100)

    def guess(self, guess):
        return self.check_guess(guess, self.secret_freq)

class Evaluation:
    CORRECT = 0,
    CLOSE = 1,
    WRONG = 2