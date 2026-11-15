from game_engine import Engine
from . import colors
class Client:
    def __init__(self, engine = Engine()):
        self.engine = engine

    def start_game(self):
        self.engine.start_game()

    def stop_game(self):
        self.engine.stop_game()

    def guess(self, guess_freq):
        num = self.engine.guess(guess_freq)


    def print_clues(self):
        pass