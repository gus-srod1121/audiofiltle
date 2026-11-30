import sys

from game_client.game_manager import GameManager
from game_client.scenes import SCENES


def main(args):
    game: GameManager = GameManager()
    game.init()
    print(args)
    if len(args) == 1:
        game.run()
    else:
        match int(args[1]):
            case 0:
                game.run(SCENES.PAGE_NOT_FOUND)
            case 1:
                game.run(SCENES.MAIN_MENU)
            case 2:
                game.run(SCENES.GAME_SCENE_PLAYING)
            case 3:
                game.run(SCENES.SETTINGS)


if __name__ == "__main__":
    main(sys.argv)
