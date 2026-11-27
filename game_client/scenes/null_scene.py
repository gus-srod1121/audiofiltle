import pygame

import game_client
from game_client import game_state, ui
from game_client.game_state import GameState
from game_client.scene import Scene
from game_client.ui.ui_manager import UIManager, get_theme


class NullScene(Scene):
    def __init__(self, state: GameState):
        super().__init__(state)
        self.background = pygame.Surface(game_client.GAME_WINDOW_SIZE)
        self.background.fill((255, 0, 0))

        self.button: ui.elements.UIButton

    def enter(self, state: game_state.GameState):
        # UI
        main_rect = pygame.Rect(0, 0, 140, 40)
        main_rect.center = state.game_window_surface.get_rect().center
        main_rect.top -= 100
        ui.elements.UILabel(
            "Page Not Found",
            get_theme()["title_font_size"],
            manager=state.ui_manager,
            rect=main_rect)
        button_rect = main_rect.copy()
        button_rect.top += 100
        button_rect.size = [-get_theme()["button_padding"] for _ in range(2)]
        self.button = ui.elements.UIButton(
            text="Back to Home",
            manager=state.ui_manager,
            rect=button_rect,
            use_rect=True)

        slider_rect = pygame.Rect(50, 50, 100, 40)
        slider_rect.height = 20
        surf = pygame.Surface(slider_rect.size)
        surf.fill(pygame.Color(0,0,0))
        self.cutoff_freq_getter = ui.elements.UIPickableSurface(
            surf,
            constrain=slider_rect.copy().scale_by(10),
            rect=slider_rect,
            use_rect=True,
            manager=state.ui_manager
        )

    def process(self, state: game_state.GameState):
        super().process(state)

    def handle_event(self, state: game_state.GameState, event: pygame.event.Event):
        super().handle_event(state, event)
        if event.type == ui.UI_PRESSED and event.element == self.button:
            state.switch_scene(game_client.scenes.SCENES.MAIN_MENU(state))

    def display(self, state: GameState):
        state.game_window_surface.blit(self.background, game_client.ORIGIN_POS)
        state.ui_manager.draw_ui()
