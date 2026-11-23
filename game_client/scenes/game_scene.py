import pygame

import game_client
from game_client import game_state
from game_client.game_state import GameState
from game_client.scene import Scene


class GameScene(Scene):
    BG_COLOUR = "#88c8cc"

    def __init__(self, state: GameState):
        super().__init__(state)
        self.background = pygame.Surface(game_client.GAME_WINDOW_SIZE)
        self.background.fill(pygame.Color(GameScene.BG_COLOUR))

    def enter(self, state: game_state.GameState):
        state.engine.reset_game()

    def process(self, state: GameState):
        super().process(state)

    def handle_event(self, state: GameState, event):
        super().handle_event(state, event)

    def display(self, state: GameState):
        state.game_window_surface.blit(self.background, game_client.ORIGIN_POS)