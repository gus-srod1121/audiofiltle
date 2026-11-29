from game_client import scenes
from game_client.game_manager import GameManager
from game_client.scenes import SCENES

from test_client import TestClient as TestClient
from audio import AudioSample
from audio import AudioFilter
from assets import Assets


def main():
    game: GameManager = GameManager()
    game.init()
    game.run(scenes.SCENES.MAIN_MENU)
    # game.run(scenes.SCENES.GAME_SCENE_PLAYING)
    # game.run(scenes.SCENES.PAGE_NOT_FOUND)
    # game.run()

    # client = TestClient()
    # client.run_game()


if __name__ == "__main__":
    main()
