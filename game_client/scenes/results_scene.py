from typing import Any, Dict

import pygame

from game_client import game_state, ui, GAME_WINDOW_WIDTH, GAME_WINDOW_SIZE, ORIGIN_POS
from game_client.scene import Scene
from game_client.scenes import game_scene, main_menu
from game_client.ui.ui_manager import get_theme


class ResultsScene(Scene):

    def __init__(self, state: game_state.GameState):
        super().__init__(state)

        self.background: pygame.Surface
        self.main_menu_button: ui.elements.UIButton
        self.replay_button: ui.elements.UIButton

    def enter(self, state: game_state.GameState):
        super().enter(state)

        self.init_ui(state, state.get_game_result())
        print(state.get_game_result())

    def handle_event(self, state: game_state.GameState, event):
        super().handle_event(state, event)

        if event.type == ui.UI_PRESSED:
            if event.element == self.main_menu_button:
                state.switch_scene(main_menu.MainMenuScene(state))
            if event.element == self.replay_button:
                state.switch_scene(game_scene.GameScene(state))

    def display(self, state: game_state.GameState):
        super().display(state)

        state.game_window_surface.blit(self.background, ORIGIN_POS)
        state.ui_manager.draw_ui()

    def init_ui(self, state: game_state.GameState, results: Dict[str, Any]):
        theme = get_theme()

        self.background = pygame.Surface(GAME_WINDOW_SIZE)
        self.background.fill(theme["win_colour"] if results["result"]["won"] else theme["lose_colour"])

        title = "You Win!" if results["result"]["won"] else "You Lost..."
        title_rect = pygame.Rect(0, theme["container_padding"], GAME_WINDOW_WIDTH, -1)
        ui.elements.UILabel(
            text=title,
            size=theme["title_font_size"],
            manager=state.ui_manager,
            rect=title_rect
        )
