import pygame
import pygame_gui

import game_client
from game_client import game_state
from game_client import scene


class MainMenuScene(scene.Scene):
    def __init__(self, state: game_state.GameState):
        super().__init__(state)
        self.background = pygame.Surface(game_client.GAME_WINDOW_SIZE)
        self.background.fill((33, 109, 250))

    def enter(self, state: game_state.GameState):
        # UI
        center_anchors = {"center": "center"}
        pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(0, -20, game_client.GAME_WINDOW_WIDTH, 100),
            text="AudioFiltl",
            manager=state.ui_manager,
            anchors=center_anchors
        )

        self.start_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(0, 20, 100, 20),
            text="Start",
            manager=state.ui_manager,
            anchors=center_anchors
        )

    def process(self, state: game_state.GameState):
        super().process(state)

    def handle_event(self, state: game_state.GameState, event: pygame.event.Event):
        if event.type == pygame_gui.UI_BUTTON_PRESSED and event.ui_element == self.start_button:
            state.switch_scene(game_client.scenes.SCENES.GAME_SCENE_PLAYING(state))

    def display(self, state: game_state.GameState):
        state.game_window_surface.blit(self.background, game_client.ORIGIN_POS)
        state.ui_manager.draw_ui(state.game_window_surface)
