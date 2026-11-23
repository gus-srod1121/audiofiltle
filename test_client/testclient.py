from game_engine import GameEngine
from audio import AudioSample

class TestClient:
    """This is a client only used for testing the game engine. It will not be used in the project."""
    def __init__(self, game_engine=GameEngine()):
        self.engine = game_engine

    def run_game(self):
        game = self.engine
        game.start_game()

        print("=" * 20)
        print("AUDIOFILTLE")
        print("=" * 20)

        print(f"Target Freq Range: {game.FREQ_RANGE[0]} Hz to {game.FREQ_RANGE[1]} Hz")
        print(f"Guess within {game.WIN_MARGIN} in under {game.MAX_ATTEMPTS} to win!")

        while True:
            if not game.is_running:
                print("YOU WIN!" if game.won else "YOU LOSE")
                choice = self.promptConfirm("Would you like to play again?")
                if (choice):
                    game.reset_game()
                    print("=" * 20)
                    print("RESTARTING GAME")
                    print("=" * 20)
                    continue
                else:
                    print("Goodbye!")
                    return

            print(f"{game.attempts_left} attempts remaining.")
            guess_freq = self.promptNumInput("Enter a frequency (or 0 for playback):")

            if (guess_freq == 0):
                AudioSample(game.target_freq).play()
                continue

            result = game.guess(guess_freq)
            status = result["status"]

            match(status):
                case "CORRECT":
                    print(f"CORRECT! The real frequency was {game.target_freq}!")
                case "TOO_LOW":
                    print("Too low")
                case "TOO_HIGH":
                    print("Too high")
                case "_":
                    print("Error reading result")

    def promptConfirm(self, prompt: str):
        while True:
            choice = input(prompt + " (Y/N) ").strip().upper()
            if len(choice) < 1 or choice[0] == 'N':
                return False
            elif choice[0] == 'Y':
                return True

            print("You must answer with Y or N\n")

    def promptNumInput(self, prompt: str):
        while True:
            answer = input(prompt + " ")
            try:
                return int(answer)
            except ValueError:
                print("Answer must be a whole number")
