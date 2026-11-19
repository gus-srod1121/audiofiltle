from game_client import scenes
from game_client.game_manager import GameManager
from game_client.scenes import SCENES

from test_client import Client as TestClient


def main():
    game: GameManager = GameManager()
    game.init()
    # game.run(scenes.SCENES.MAIN_MENU)
    game.run()

    # client = TestClient()
    # client.run_game()


if __name__ == "__main__":
    main()
