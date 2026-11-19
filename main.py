from game_client.game_manager import GameManager


def main():
    game: GameManager = GameManager()
    game.init()
    game.run()

if __name__ == "__main__":
    main()