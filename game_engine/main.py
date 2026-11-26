import random
from assets import Assets
from game_engine import GameEngine
from audio import AudioFilter

def main():
    game_engine = GameEngine()

    # It works!
    random_example_target = game_engine.generate_random_target_game_audio()
    print(random_example_target)

if __name__ == "__main__":
    main()