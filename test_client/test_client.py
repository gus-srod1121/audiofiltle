from game_engine import GameEngine
from audio import AudioSample, AudioFilter

class TestClient:
    """This is a client only used for testing the game engine. It will not be used in the project."""
    def __init__(self, game_engine=GameEngine()):
        self.game = game_engine

    def run_game(self):
        # game = self.game
        # game.start_game()
        pass

    @staticmethod
    def prompt_confirm(prompt: str):
        while True:
            choice = input(prompt + " (Y/N) ").strip().upper()
            if len(choice) < 1 or choice[0] == 'N':
                return False
            elif choice[0] == 'Y':
                return True

            print("You must answer with Y or N\n")

    @staticmethod
    def prompt_num_input(prompt: str):
        while True:
            answer = input(prompt + " ")
            try:
                return int(answer)
            except ValueError:
                print("Answer must be a whole number")
