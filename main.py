from game_client.game_manager import GameManager

from test_client import Client as TestClient


def main():
    game: GameManager = GameManager()
    game.init()
    game.run()

    # client = TestClient()
    # client.run_game()


if __name__ == "__main__":
    main()
