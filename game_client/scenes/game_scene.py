import pygame

import game_client

from game_client.ui import ui_manager
from game_client import game_state, ui
from game_client.game_state import GameState
from game_client.scene import Scene
from game_client import scenes


class GameScene(Scene):
    BG_COLOUR = "#88c8cc"

    def __init__(self, state: GameState):
        super().__init__(state)

        # Theme
        self.background = pygame.Surface(game_client.GAME_WINDOW_SIZE)
        self.background.fill(pygame.Color(GameScene.BG_COLOUR))

    # --- Scene Processing ---

    def enter(self, state: game_state.GameState):
        state.engine.reset_game()
        target_freq = state.engine.target_freq
        # UI
        center_anchors = {"center": "center"}
        self.init_ui(state.ui_manager)

    def process(self, state: GameState):
        super().process(state)

    def handle_event(self, state: GameState, event: pygame.Event):
        super().handle_event(state, event)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                state.switch_scene(scenes.SCENES.MAIN_MENU(state))

    def display(self, state: GameState):
        state.game_window_surface.blit(self.background, game_client.ORIGIN_POS)

        state.ui_manager.draw_ui()

    # --- End ---

    # --- UI ---

    def init_ui(self, ui_state: ui_manager.UIManager):
        pass
        # Title
        title_rect = pygame.Rect(0, 20, game_client.GAME_WINDOW_WIDTH, 40)
        ui.elements.UILabel(
            "AudioFiltl - Recreate the sound!",
            size=ui_manager.get_theme()["h1_font_size"],
            rect=title_rect,
            manager=ui_state
        )
