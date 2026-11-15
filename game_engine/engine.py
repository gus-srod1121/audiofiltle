import random
from . import colors

class Engine:
    MAX_ATTEMPTS = 5
    CORRECT_PRECISION = 500
    CLOSE_PRECISION = 2000


    secret_freq = 0
    attempt_count = 0

    def check_guess(self, guess, secret_value):
        dist = abs(secret_value - guess)
        if dist < self.CORRECT_PRECISION:
            return colors.Colors.GREEN
        elif dist < self.CLOSE_PRECISION:
            return colors.Colors.YELLOW
        else:
            return colors.Colors.GRAY
    

    def generate_secret_freq(self):
        self.secret_freq = random.randrange(200, 20000, step=100)