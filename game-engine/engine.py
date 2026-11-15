import random

class Engine:
    MAX_ATTEMPTS = 5
    attempt_count = 0

    secret_freq = 0

    def check_guess(guess, secret_value):
        pass

    def generate_secret_freq():
        return random.randrange(200, 20000, step=100)