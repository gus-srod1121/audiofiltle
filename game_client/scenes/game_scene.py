import pygame

import game_client
from game_client import game_state, ui
from game_client import scenes
from game_client.game_state import GameState
from game_client.scene import Scene
from game_client.scenes.results_scene import ResultsScene
from game_client.ui import ui_manager
from game_engine import GameGuessComponents


class GameScene(Scene):
    ON_ENTER_EVENT = pygame.event.custom_type()
    ON_ENTER_DELAY = 500

    def __init__(self, state: GameState):
        super().__init__(state)

        # UI
        self.background = pygame.Surface(game_client.GAME_WINDOW_SIZE)
        self.background.fill(ui_manager.get_theme()["bg_window"])

        self.og_sound_getter: ui.elements.UISlideshowMenu
        self.pass_filter_getter: ui.elements.UISlideshowMenu
        self.cutoff_freq_getter: ui.elements.UISlider
        self.convolution_sounds_getter: ui.elements.UISlideshowMenu
        self.submit_guess_button: ui.elements.UIButton

    # --- Scene Processing ---

    def enter(self, state: game_state.GameState):
        state.engine.stop_game()

        # UI
        self.init_ui(state)
        pygame.time.set_timer(GameScene.ON_ENTER_EVENT, GameScene.ON_ENTER_DELAY, 1)

    def handle_event(self, state: GameState, event: pygame.Event):
        super().handle_event(state, event)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                state.switch_scene(scenes.SCENES.MAIN_MENU(state))

        if event.type == GameScene.ON_ENTER_EVENT:
            state.engine.start_game()
            self.init_form(state)
            state.engine.play_target_audio()

        if event.type == ui.UI_PRESSED:
            if event.element == self.submit_guess_button:
                self._on_guess(state)

    def display(self, state: GameState):
        state.game_window_surface.blit(self.background, game_client.ORIGIN_POS)

        state.ui_manager.draw_ui()

    # --- End ---

    # --- Game ---
    def _on_guess(self, state: GameState):
        guess = GameGuessComponents(
            self.og_sound_getter.get_value(),
            self.pass_filter_getter.get_value(),
            self.cutoff_freq_getter.get_value(),
            self.convolution_sounds_getter.get_value()
        )
        game_result = state.engine.submit_guess(guess)
        state.game_results.append(
            {
                "guess": guess,
                "result": game_result
            }
        )
        state.switch_scene(ResultsScene(state))

    # -- End ---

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

    def init_form(self, state):
        ui_state: ui_manager.UIManager = state.ui_manager
        theme = ui_manager.get_theme()

        # Guessing
        form_rect = pygame.Rect(theme["container_padding"], theme["container_padding"], 100, 80)

        # OG Sounds
        options = state.engine.get_original_sound_options()
        self.og_sound_getter = ui.elements.UISlideshowMenu(
            [
                (option.name, option) for option in options
            ],
            "Original Audio's Song",
            rect=form_rect,
            manager=ui_state,
        )

        # Filter passes (Low, High)
        form_rect = form_rect.copy()
        form_rect.top = form_rect.bottom + theme["item_margins"]
        options = state.engine.get_pass_filter_options()
        self.pass_filter_getter = ui.elements.UISlideshowMenu(
            [
                (option.name, option) if option is not None else ("None", None)
                for option in options
            ],
            "Filter Types",
            rect=form_rect,
            manager=ui_state,
        )

        # Cutoff Frequency
        form_rect = form_rect.copy()
        form_rect.top = form_rect.bottom + theme["item_margins"]
        slider_rect = form_rect.copy()
        self.cutoff_freq_getter = ui.elements.UISlider(
            state.engine.RAND_CUTOFF_FREQ_RANGE,
            f"Cutoff Frequency: {state.engine.RAND_CUTOFF_FREQ_RANGE})",
            rect=slider_rect,
            use_rect=True,
            manager=ui_state,
        )

        # Convolution Sounds
        form_rect = form_rect.copy()
        form_rect.top = slider_rect.bottom + theme["item_margins"]
        options = state.engine.get_convolution_options()
        self.convolution_sounds_getter = ui.elements.UISlideshowMenu(
            [
                (option.name, option) if option is not None else ("None", None)
                for option in options
            ],
            "Convolution Sounds",
            rect=form_rect,
            manager=ui_state
        )

        form_rect = form_rect.copy()
        form_rect.top = form_rect.bottom + theme["item_margins"]
        form_rect.size = (-1, -1)
        self.submit_guess_button = ui.elements.UIButton(
            text="SUBMIT GUESS",
            use_rect=True,
            rect=form_rect,
            manager=ui_state
        )
