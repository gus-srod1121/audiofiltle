from typing import Any, Dict, Tuple, ItemsView

import pygame

from game_client import game_state, ui, GAME_WINDOW_WIDTH, GAME_WINDOW_SIZE, ORIGIN_POS, GAME_WINDOW_HEIGHT
from game_client.scene import Scene
from game_client.scenes import game_scene, main_menu
from game_client.ui.ui_manager import get_theme, get_scaled_button
from game_client.ui.ui_resources import UIResources
from game_engine import GameGuessComponents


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

        # Background
        self.background = pygame.Surface(GAME_WINDOW_SIZE)
        self.background.fill(theme["win_colour"] if results["result"]["won"] else theme["lose_colour"])

        # Title
        title = "You Win!" if results["result"]["won"] else "You Lost..."
        main_rect = pygame.Rect(0, 0, GAME_WINDOW_WIDTH // 2, -1)
        main_rect.centerx = 3 * GAME_WINDOW_WIDTH // 4
        main_rect.centery = GAME_WINDOW_HEIGHT // 2
        ui.elements.UILabel(
            text=title,
            size=theme["title_font_size"],
            manager=state.ui_manager,
            rect=main_rect
        )

        # Replay
        button_rect = main_rect.copy()
        # button_rect.size = (-theme["menu_button_paddingx"], -theme["menu_button_paddingy"])
        button_rect.size = get_scaled_button(UIResources.LongRoundedButton.UP, 1.2).size
        button_rect.top = main_rect.bottom
        self.replay_button = ui.elements.UIImageButton(
            button_up=UIResources.LongRoundedButton.UP,
            button_hovered=UIResources.LongRoundedButton.HOVERED,
            button_active=UIResources.LongRoundedButton.ACTIVE,
            text="Play Again",
            manager=state.ui_manager,
            rect=button_rect,
            use_rect=True)
        button_rect.centerx = main_rect.centerx

        # Main Menu
        menu_button_rect = button_rect.copy()
        # menu_button_rect.size = (-theme["menu_button_paddingx"], -theme["menu_button_paddingy"])
        button_rect.size = get_scaled_button(UIResources.LongRoundedButton.UP, 1.2).size
        menu_button_rect.top = button_rect.centery + 2 * theme["item_margins"]
        self.main_menu_button = ui.elements.UIImageButton(
            button_up=UIResources.LongRoundedButton.UP,
            button_hovered=UIResources.LongRoundedButton.HOVERED,
            button_active=UIResources.LongRoundedButton.ACTIVE,
            text="Back to Main Menu",
            manager=state.ui_manager,
            rect=menu_button_rect,
            use_rect=True)
        menu_button_rect.centerx = main_rect.centerx

        # Guess Values
        self._print_guess(state, results["guess"])
        self._print_answer(state, results["result"]["target"])

    def _print_guess(self, state: game_state.GameState, guess: GameGuessComponents):
        theme = get_theme()
        main_rect = ResultsScene.get_main_rect()
        main_rect.top = theme["container_padding"]

        # Guess Box
        guess_background = pygame.Surface(main_rect.size)
        guess_background.fill(theme["bg_normal"])
        self.background.blit(guess_background, main_rect)

        # Guess Title
        main_rect.left += theme["container_padding"] // 2
        main_rect.top += theme["container_padding"] // 2
        main_rect.size = (-1, -1)
        ui.elements.UILabel(
            text="Guess:",
            size=theme["h1_font_size"],
            manager=state.ui_manager,
            rect=main_rect
        )

        ResultsScene._create_list(state, main_rect, ResultsScene._format_guess(guess).items())

    def _print_answer(self, state: game_state.GameState, answer: GameGuessComponents):
        theme = get_theme()
        main_rect = ResultsScene.get_main_rect()
        main_rect.bottom = GAME_WINDOW_HEIGHT - theme["container_padding"]

        # Answer Box
        guess_background = pygame.Surface(main_rect.size)
        guess_background.fill(theme["win_colour"])
        self.background.blit(guess_background, main_rect)

        # Answer Title
        main_rect.left += theme["container_padding"] // 2
        main_rect.top += theme["container_padding"] // 2
        main_rect.size = (-1, -1)
        ui.elements.UILabel(
            text="Correct Answer:",
            size=theme["h1_font_size"],
            manager=state.ui_manager,
            rect=main_rect
        )

        ResultsScene._create_list(state, main_rect, ResultsScene._format_guess(answer).items())

    @staticmethod
    def _create_list(state: game_state.GameState, main_rect: pygame.Rect, values: ItemsView[str, str]):
        theme = get_theme()
        prev_rect = main_rect.copy()
        prev_rect.left += theme["caption_value_offsetx"]
        for label, value in values:
            next_rect = prev_rect.copy()
            next_rect.top = prev_rect.bottom + theme["item_margins"]
            next_rect.size = (-1, -1)
            ui.elements.UILabel(
                text=label + ": " + value,
                size=theme["font_size"],
                manager=state.ui_manager,
                rect=next_rect
            )
            next_rect.left = main_rect.left
            prev_rect = next_rect

    @staticmethod
    def _format_guess(guess: GameGuessComponents):
        return {
            "Original Sound": "None" if guess.original_sound_path is None else guess.original_sound_path.name,
            "Pass Filter": "None" if guess.pass_filter_type is None else guess.pass_filter_type.name,
            "Cutoff Frequencies": "N/A" if guess.pass_filter_type is None else str(guess.cutoff_frequency),
            "Convolution Sound": "None" if guess.convolution_sound_path is None else guess.convolution_sound_path.name,
            "Pitch Shift": "None" if guess.pitch_semitones is None else str(int(guess.pitch_semitones)),
        }

    @staticmethod
    def get_main_rect():
        theme = get_theme()
        return pygame.Rect(
            theme["container_padding"], 0,
            GAME_WINDOW_WIDTH // 2 - theme["container_padding"], GAME_WINDOW_HEIGHT // 2.3)
