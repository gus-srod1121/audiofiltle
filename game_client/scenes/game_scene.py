import pygame

import game_client
from game_client import game_state, ui
from game_client import scenes
from game_client.game_state import GameState
from game_client.scene import Scene
from game_client.scenes.results_scene import ResultsScene
from game_client.ui import ui_manager
from game_client.ui.ui_resources import UIResources
from game_engine import GameGuessComponents, GameEngine
from graph import frequency_domain_surface


class GameScene(Scene):
    GRAPH_MAX_FREQUENCY = 6000
    GRAPH_MIN_DB = -70
    VOLUME = 1

    ON_ENTER_EVENT = pygame.event.custom_type()
    ON_ENTER_DELAY = 500

    def __init__(self, state: GameState):
        super().__init__(state)

        # State
        # Prevent lag from regenerating graph with each slider change
        self.waiting_release = False

        # UI
        self.background = pygame.Surface(game_client.GAME_WINDOW_SIZE)
        self.background.fill(ui_manager.get_theme()["bg_window"])

        self.og_sound_getter: ui.elements.UISlideshowMenu | None = None
        self.pass_filter_getter: ui.elements.UISlideshowMenu | None = None
        self.cutoff_freq_getter: ui.elements.UISlider | None = None
        self.pitch_shift_getter: ui.elements.UISlider | None = None
        self.convolution_sounds_getter: ui.elements.UISlideshowMenu | None = None
        self.submit_guess_button: ui.elements.UIImageButton

        self.my_graph_image: ui.elements.UIImage
        self.my_audio_button: ui.elements.UIImageButton
        self.correct_audio_button: ui.elements.UIImageButton

    # --- Scene Processing ---

    def enter(self, state: game_state.GameState):
        state.engine.stop_game()

        # UI
        self._init_ui(state)
        pygame.time.set_timer(GameScene.ON_ENTER_EVENT, GameScene.ON_ENTER_DELAY, 1)

    def handle_event(self, state: GameState, event: pygame.Event):
        super().handle_event(state, event)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                state.switch_scene(scenes.SCENES.MAIN_MENU(state))

        if event.type == GameScene.ON_ENTER_EVENT:
            state.engine.start_game()
            self.init_form(state)
            self.init_graphs(state)
            state.engine.play_target_audio()

        if event.type == ui.UI_VALUE_CHANGED:
            if event.element in (self.cutoff_freq_getter, self.pitch_shift_getter):
                self.waiting_release = True
            else:
                self._rebuild_my_graph(state)

        if event.type == ui.UI_RELEASED:
            if self.waiting_release:
                self.waiting_release = False
                self._rebuild_my_graph(state)

        if event.type == ui.UI_PRESSED:
            if event.element == self.my_audio_button:
                self._replay_my_audio(state)
            if event.element == self.correct_audio_button:
                self._replay_correct_audio(state)
            if event.element == self.submit_guess_button:
                self._on_guess(state)

    def display(self, state: GameState):
        state.game_window_surface.blit(self.background, game_client.ORIGIN_POS)

        state.ui_manager.draw_ui()

    # --- End ---

    # --- Game ---
    def _get_guess(self, state: GameState):
        original_sound_path = self.og_sound_getter
        pass_filter_type = self.pass_filter_getter
        cutoff_frequency = self.cutoff_freq_getter
        convolution_sound_path = self.convolution_sounds_getter
        pitch_semitones = self.pitch_shift_getter
        return GameGuessComponents(
            original_sound_path=original_sound_path if not original_sound_path else original_sound_path.get_value(),
            pass_filter_type=pass_filter_type if not pass_filter_type else pass_filter_type.get_value(),
            cutoff_frequency=cutoff_frequency if not cutoff_frequency else cutoff_frequency.get_value(),
            convolution_sound_path=(convolution_sound_path if not convolution_sound_path
                                    else convolution_sound_path.get_value()),
            pitch_semitones=pitch_semitones if not pitch_semitones else pitch_semitones.get_value(),
        )

    def _get_my_sample(self, state: GameState):
        return state.engine.build_audio_sample(
            self._get_guess(state),
            volume=GameScene.VOLUME,

        )

    def _on_guess(self, state: GameState):
        guess = self._get_guess(state)
        game_result = state.engine.submit_guess(guess)
        state.game_results.append(
            {
                "guess": guess,
                "result": game_result
            }
        )
        state.switch_scene(ResultsScene(state))

    def _rebuild_my_graph(self, state: GameState):
        self.my_graph_image.set_image(
            self._get_my_graph_image(state)
        )

    def _get_my_graph_image(self, state):
        return frequency_domain_surface(
            self._get_my_sample(state),
            max_freq=GameScene.GRAPH_MAX_FREQUENCY,
            min_db=GameScene.GRAPH_MIN_DB
        )

    def _replay_my_audio(self, state: GameState):
        state.engine.play_audio_sample(self._get_my_sample(state))

    def _replay_correct_audio(self, state: GameState):
        state.engine.play_target_audio()

    # -- End ---

    # --- UI ---

    def _init_ui(self, state: GameState):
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

    def init_graphs(self, state: GameState):
        theme = ui_manager.get_theme()
        main_rect = pygame.Rect(
            0, 2 * theme["container_padding"],
               game_client.GAME_WINDOW_WIDTH // 2, -theme["item_margins"])

        # Title
        ui.elements.UILabel(
            "Your Creation",
            size=theme["h1_font_size"],
            rect=main_rect,
            manager=state.ui_manager
        )
        main_rect.centerx = 3 * game_client.GAME_WINDOW_WIDTH // 4 - theme["container_padding"]

        # Graph
        my_graph_rect = main_rect.copy()
        image = self._get_my_graph_image(state)
        img_aspect = image.width / image.height
        img_width = my_graph_rect.width - theme["item_margins"]
        img_height = img_width // img_aspect
        my_graph_rect.height = img_height
        self.my_graph_image = ui.elements.UIImage(
            image=image,
            size=(img_width, img_height),
            rect=my_graph_rect,
            manager=state.ui_manager
        )
        my_graph_rect.top = main_rect.bottom + theme["item_margins"]
        my_graph_rect.centerx = main_rect.centerx

        # Play My Audio Button
        btn_container_rect = main_rect.copy()
        btn_container_rect.height = game_client.GAME_WINDOW_HEIGHT - my_graph_rect.bottom
        btn_container_rect.top = my_graph_rect.bottom

        my_btn_rect = btn_container_rect.copy()
        my_btn_rect.size = ui_manager.get_scaled_button(UIResources.LongRoundedButton.UP).size
        print(my_btn_rect.size)
        self.my_audio_button = ui.elements.UIImageButton(
            button_up=UIResources.LongRoundedButton.UP,
            button_hovered=UIResources.LongRoundedButton.HOVERED,
            button_active=UIResources.LongRoundedButton.ACTIVE,
            text="Play Yours",
            rect=my_btn_rect,
            use_rect=True,
            manager=state.ui_manager
        )
        my_btn_rect.left = btn_container_rect.left + theme["container_padding"]

        # Play Correct Audio Button

        correct_btn_rect = btn_container_rect.copy()
        correct_btn_rect.size = ui_manager.get_scaled_button(UIResources.LongRoundedButton.UP).size
        self.correct_audio_button = ui.elements.UIImageButton(
            button_up=UIResources.LongRoundedButton.UP,
            button_hovered=UIResources.LongRoundedButton.HOVERED,
            button_active=UIResources.LongRoundedButton.ACTIVE,
            text="Play Target",
            rect=correct_btn_rect,
            use_rect=True,
            manager=state.ui_manager
        )
        correct_btn_rect.right = btn_container_rect.right - theme["container_padding"]

        # Submit Button
        form_rect = btn_container_rect.copy()
        form_rect.size = ui_manager.get_scaled_button(UIResources.LongRoundedButton.UP, 1.1).size
        self.submit_guess_button = ui.elements.UIImageButton(
            button_up=UIResources.LongRoundedButton.UP,
            button_hovered=UIResources.LongRoundedButton.HOVERED,
            button_active=UIResources.LongRoundedButton.ACTIVE,
            text="SUBMIT GUESS",
            use_rect=True,
            rect=form_rect,
            manager=state.ui_manager
        )
        form_rect.centerx = btn_container_rect.centerx
        form_rect.bottom = btn_container_rect.bottom

    def init_form(self, state):
        ui_state: ui_manager.UIManager = state.ui_manager
        theme = ui_manager.get_theme()

        # Guessing
        form_rect = pygame.Rect(theme["container_padding"], 2 * theme["container_padding"], 100, 70)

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
        if state.engine.difficulty.allow_pass_filter:
            form_rect = self._pass_filter_getter(state, form_rect)

        # Cutoff Frequency
        if state.engine.difficulty.allow_guessing_cutoff:
            form_rect = self._cutoff_slider(state, form_rect)

        # Convolution Sounds
        if state.engine.difficulty.allow_convolution:
            form_rect = self._convolution_getter(state, form_rect)

        # Pitch Shifting
        if state.engine.difficulty.allow_pitch_shifts:
            self._pitch_slider(state, form_rect)

    @ui_manager.create_next_element
    def _pass_filter_getter(self, state: GameState, form_rect: pygame.Rect):
        form_rect.top -= ui_manager.get_theme()["item_margins"]
        options = state.engine.get_pass_filter_options()
        self.pass_filter_getter = ui.elements.UISlideshowMenu(
            [
                (option.name, option) if option is not None else ("None", None)
                for option in options
            ],
            "Filter Types",
            rect=form_rect,
            manager=state.ui_manager,
        )
        return form_rect

    @ui_manager.create_slider
    def _cutoff_slider(self, state: GameState, slider_rect: pygame.Rect):
        self.cutoff_freq_getter = ui.elements.UISlider(
            state.engine.RAND_CUTOFF_FREQ_RANGE,
            f"Cutoff Frequency: {state.engine.RAND_CUTOFF_FREQ_RANGE})",
            rect=slider_rect,
            use_rect=True,
            manager=state.ui_manager,
            suffix="Hz"
        )
        return slider_rect

    @ui_manager.create_next_element
    def _convolution_getter(self, state: GameState, form_rect: pygame.Rect):
        options = state.engine.get_convolution_options()
        self.convolution_sounds_getter = ui.elements.UISlideshowMenu(
            [
                (option.name, option) if option is not None else ("None", None)
                for option in options
            ],
            "Convolution Sounds",
            rect=form_rect,
            manager=state.ui_manager
        )
        return form_rect

    @ui_manager.create_slider
    def _pitch_slider(self, state: GameState, slider_rect: pygame.Rect):
        pitch_range = GameEngine.get_pitch_range()
        pitch_range = (pitch_range[0], pitch_range[-1])
        self.pitch_shift_getter = ui.elements.UISlider(
            pitch_range,
            f"Pitch: {list(pitch_range)}",
            rect=slider_rect,
            use_rect=True,
            manager=state.ui_manager,
            suffix="steps"
        )
        return slider_rect
