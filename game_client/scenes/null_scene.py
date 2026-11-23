import pygame

import game_client
from game_client import game_state
from game_client.game_state import GameState
from game_client.scene import Scene
from game_client.ui_manager import UIManager


class NullScene(Scene):
    def __init__(self, state: GameState):
        super().__init__(state)
        self.background = pygame.Surface(game_client.GAME_WINDOW_SIZE)
        self.background.fill((255, 0, 0))

    def enter(self, state: game_state.GameState):
        # UI
        center_anchors = {"center": "center"}
        # pygame_gui.elements.UILabel(
        #     relative_rect=pygame.Rect(0, -20, game_client.GAME_WINDOW_WIDTH, 100),
        #     text="Page Not Found",
        #     manager=state.ui_manager,
        #     anchors=center_anchors
        # )
        # self.button = pygame_gui.elements.UIButton(
        #     relative_rect=pygame.Rect(0, 20, 100, 30),
        #     text="Back to Home",
        #     manager=state.ui_manager,
        #     anchors=center_anchors
        # )

    def process(self, state: game_state.GameState):
        super().process(state)

    def handle_event(self, state: game_state.GameState, event: pygame.event.Event):
        super().handle_event(state, event)
        if event.type == UIManager.UI_BUTTON_PRESSED and event.ui_element == self.button:
            state.switch_scene(game_client.scenes.SCENES.MAIN_MENU(state))

    def display(self, state: GameState):
        state.game_window_surface.blit(self.background, game_client.ORIGIN_POS)
        state.ui_manager.draw_ui(state.game_window_surface)
