from game_engine import Engine
from . import Colors
class Client:
    def __init__(self, engine = Engine()):
        self.engine = engine

    def start_game(self):
        self.engine.start_game()

        print("Guess the correct frequency:")
        self.run_game()

    def run_game(self):
        while True:
            guess = input("Your guess: ")
            try:
                guess = int(guess)
            except ValueError:
                print("Invalid Input")
                continue

            distance = self.__guess(guess)
            dist_color = Colors(distance)
            print(f"Distance: {dist_color.name}")
            if (distance == 0):
                print("YOU WIN!")
                break
            else:
                if (not self.engine.attempts_remaining):
                    print("YOU LOSE!")
                    break


    def stop_game(self):
        self.engine.stop_game()

    def __guess(self, guess_freq):
        num = self.engine.guess(guess_freq)


    def __print_clues(self):
        pass