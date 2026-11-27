import pygame

import game_client
from game_client import game_state, ui
from game_client import scenes
from game_client.game_state import GameState
from game_client.scene import Scene
from game_client.ui import ui_manager


class GameScene(Scene):
    BG_COLOUR = "#88c8cc"
    ON_ENTER_EVENT = pygame.event.custom_type()
    ON_ENTER_DELAY = 500

    def __init__(self, state: GameState):
        super().__init__(state)

        # UI
        self.background = pygame.Surface(game_client.GAME_WINDOW_SIZE)
        self.background.fill(pygame.Color(GameScene.BG_COLOUR))

    # --- Scene Processing ---

    def enter(self, state: game_state.GameState):
        state.engine.stop_game()

        # UI
        self.init_ui(state)
        pygame.time.set_timer(GameScene.ON_ENTER_EVENT, GameScene.ON_ENTER_DELAY, 1)

    def process(self, state: GameState):
        super().process(state)

    def handle_event(self, state: GameState, event: pygame.Event):
        super().handle_event(state, event)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                state.switch_scene(scenes.SCENES.MAIN_MENU(state))

        if event.type == GameScene.ON_ENTER_EVENT:
            state.engine.start_game()
            state.engine.play_target_audio()

    def display(self, state: GameState):
        state.game_window_surface.blit(self.background, game_client.ORIGIN_POS)

        state.ui_manager.draw_ui()

    # --- End ---

    # --- UI ---

    def init_ui(self, state: GameState):
        ui_state: ui_manager.UIManager = state.ui_manager
        theme = ui_manager.get_theme()

        # Title
        title_rect = pygame.Rect(0, ui_manager.get_theme()["container_padding"], game_client.GAME_WINDOW_WIDTH, -1)
        ui.elements.UILabel(
            "AudioFiltl - Recreate the sound!",
            size=theme["h1_font_size"],
            rect=title_rect,
            manager=ui_state
        )

        # Guessing
        form_rect = pygame.Rect()
        sounds = state.engine.get_original_sound_options()
        ui.elements.UISlideshowMenu(
            [
                (option.name, option) for option in sounds
            ],
            "Original Audio's Song",
            rect=pygame.Rect(25, 25, 1, 1),
            manager=ui_state,
        )
