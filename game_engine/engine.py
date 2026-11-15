import random

class Engine:
    FREQ_RANGE = [200, 20_000]

    MAX_ATTEMPTS = 5
    WIN_MARGIN = 500

    is_running = False

    secret_freq = 0
    attempt_count = 0

    def start_game(self):
        self.is_running = True

        self.generate_secret_freq()
        self.attempt_count = 0

    def stop_game(self):
        self.is_running = False
        self.attempt_count = 0

    def check_guess(self, guess, secret_value):
        dist = abs(secret_value - guess)
        if dist < self.WIN_MARGIN:
            return Evaluation.CORRECT
        elif dist < self.WIN_MARGIN * 4:
            return Evaluation.CLOSE
        else:
            return Evaluation.WRONG

    def generate_secret_freq(self):
        self.secret_freq = random.randrange(200, 20000, step=100)

    def guess(self, guess):
        self.attempt_count += 1
        return self.check_guess(guess, self.secret_freq)

    def attempts_remaining(self):
        if (self.attempt_count < self.MAX_ATTEMPTS):
            self.stop_game
            return False

class Evaluation:
    CORRECT = 0,
    CLOSE = 1,
    WRONG = 2