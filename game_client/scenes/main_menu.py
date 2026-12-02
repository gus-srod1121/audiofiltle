import pygame

import game_client
from game_client import game_state, ui
from game_client import scene
from game_client.ui import ui_manager
from game_client.ui.ui_manager import get_theme


class MainMenuScene(scene.Scene):
    def __init__(self, state: game_state.GameState):
        super().__init__(state)
        self.background = pygame.Surface(game_client.GAME_WINDOW_SIZE)
        self.background.fill(ui_manager.get_theme()["bg_window"])

        # UI
        self.start_button: ui.elements.UIButton
        self.settings_button: ui.elements.UIButton
        self.quit_button: ui.elements.UIButton

    def enter(self, state: game_state.GameState):
        # UI
        theme = get_theme()
        main_rect = pygame.Rect(
            theme["container_padding"] * 2,
            game_client.GAME_WINDOW_HEIGHT // 3,
            -1,
            -1)

        ui.elements.UILabel(
            "AudioFiltle",
            theme["title_font_size"],
            colour=theme["bg_normal"],
            manager=state.ui_manager,
            rect=main_rect)

        button_rect = main_rect.copy()
        button_rect.size = (-theme["menu_button_paddingx"], -theme["menu_button_paddingy"])
        button_rect.top = main_rect.bottom + theme["item_margins"]
        button_rect.left = main_rect.left + theme["container_padding"]
        self.start_button = ui.elements.UIButton(
            text="Start",
            manager=state.ui_manager,
            rect=button_rect,
            use_rect=True)

        button_rect = button_rect.copy()
        button_rect.top = button_rect.bottom + theme["item_margins"]
        self.settings_button = ui.elements.UIButton(
            text="Settings",
            manager=state.ui_manager,
            rect=button_rect,
            use_rect=True)

        button_rect = button_rect.copy()
        button_rect.top = button_rect.bottom + theme["item_margins"]
        self.quit_button = ui.elements.UIButton(
            text="Quit",
            manager=state.ui_manager,
            rect=button_rect,
            use_rect=True)

    def process(self, state: game_state.GameState):
        super().process(state)

    def handle_event(self, state: game_state.GameState, event: pygame.event.Event):
        if event.type == ui.UI_PRESSED:
            match event.element:
                case self.start_button:
                    state.switch_scene(game_client.scenes.SCENES.GAME_SCENE_PLAYING(state))
                case self.settings_button:
                    state.switch_scene(game_client.scenes.SCENES.SETTINGS(state))
                case self.quit_button:
                    state.quit()

    def display(self, state: game_state.GameState):
        state.game_window_surface.blit(self.background, game_client.ORIGIN_POS)
        state.ui_manager.draw_ui()
