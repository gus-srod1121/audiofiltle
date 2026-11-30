import pygame

import game_client
from game_client import game_state, ui
from game_client import scene
from game_client.scenes import MainMenuScene
from game_client.ui import ui_manager
from game_client.ui.ui_manager import get_theme
from game_engine import DIFFICULTY_PRESETS


class SettingsScene(scene.Scene):
    def __init__(self, state: game_state.GameState):
        super().__init__(state)
        self.background = pygame.Surface(game_client.GAME_WINDOW_SIZE)
        self.background.fill(ui_manager.get_theme()["bg_window"])

        # UI
        self.difficulty_selector: ui.elements.UISlideshowMenu
        self.main_menu_button: ui.elements.UIButton

    def enter(self, state: game_state.GameState):
        # UI
        theme = get_theme()
        main_rect = pygame.Rect(theme["container_padding"], theme["container_padding"] * 2, -1, -1)
        ui.elements.UILabel(
            "Settings",
            theme["title_font_size"],
            colour=theme["bg_normal"],
            manager=state.ui_manager,
            rect=main_rect)

        options = DIFFICULTY_PRESETS.get_difficulties()
        difficulty_rect = main_rect.copy()
        difficulty_rect.top = main_rect.bottom + theme["caption_value_offsety"]
        difficulty_rect.left = main_rect.left + theme["caption_value_offsetx"]
        self.difficulty_selector = ui.elements.UISlideshowMenu(
            [
                (option.label, option) for option in options
            ],
            "Game Difficulty:",
            rect=difficulty_rect,
            manager=state.ui_manager,
        )
        while self.difficulty_selector.get_value().label != state.engine.difficulty.label:
            self.difficulty_selector.shift_value(1)

        button_rect = main_rect.copy()
        button_rect.size = (-theme["item_margins"], -theme["item_margins"])
        self.main_menu_button = ui.elements.UIButton(
            text="Back to Main Menu",
            manager=state.ui_manager,
            rect=button_rect,
            use_rect=True)
        button_rect.top = difficulty_rect.bottom + theme["item_margins"]

    def process(self, state: game_state.GameState):
        super().process(state)

    def handle_event(self, state: game_state.GameState, event: pygame.event.Event):
        if event.type == ui.UI_PRESSED:
            if event.element == self.main_menu_button:
                state.switch_scene(MainMenuScene(state))
        if event.type == ui.UI_VALUE_CHANGED:
            if event.element == self.difficulty_selector:
                state.engine.set_difficulty(self.difficulty_selector.get_value())

    def display(self, state: game_state.GameState):
        state.game_window_surface.blit(self.background, game_client.ORIGIN_POS)
        state.ui_manager.draw_ui()
