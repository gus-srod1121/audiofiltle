import pygame

import game_client
from game_client import game_state, ui
from game_client import scene
from game_client.ui.ui_manager import get_theme


class MainMenuScene(scene.Scene):
    def __init__(self, state: game_state.GameState):
        super().__init__(state)
        self.background = pygame.Surface(game_client.GAME_WINDOW_SIZE)
        self.background.fill((33, 109, 250))

        # UI
        self.start_button: ui.elements.UIButton

    def enter(self, state: game_state.GameState):
        # UI
        main_rect = pygame.Rect(0, 0, 80, 40)
        main_rect.center = state.game_window_surface.get_rect().center
        main_rect.top -= 100
        ui.elements.UILabel(
            "AudioFiltl",
            get_theme()["title_font_size"],
            colour=get_theme()["bg_normal"],
            manager=state.ui_manager,
            rect=main_rect)
        button_rect = main_rect.copy()
        button_rect.top += 100
        self.start_button = ui.elements.UIButton(
            text="Start",
            manager=state.ui_manager,
            rect=button_rect,
            use_rect=True)
        button_rect = button_rect.copy()
        button_rect.top += 50
        self.quit_button = ui.elements.UIButton(
            text="Quit",
            manager=state.ui_manager,
            rect=button_rect,
            use_rect=True)

    def process(self, state: game_state.GameState):
        super().process(state)

    def handle_event(self, state: game_state.GameState, event: pygame.event.Event):
        pass
        if event.type == ui.UI_PRESSED:
            match event.element:
                case self.start_button:
                    state.switch_scene(game_client.scenes.SCENES.GAME_SCENE_PLAYING(state))
                case self.quit_button:
                    state.quit()

    def display(self, state: game_state.GameState):
        state.game_window_surface.blit(self.background, game_client.ORIGIN_POS)
        state.ui_manager.draw_ui()
