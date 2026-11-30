from enum import Enum, auto
from typing import Any, Dict, List

import pygame.display

import game_client.scene
from game_client.ui.ui_manager import UIManager
from game_engine import GameEngine


class ProcessState(Enum):
    CREATED = auto()
    INITIALIZED = auto()
    RUNNING = auto()
    QUIT = auto()


class GameState:
    # --- Exceptions ---
    class IllegalStateException(Exception):
        def __init__(self, name, *args: object):
            self.name = name

        def __str__(self) -> str:
            return "Attempt to access uninitialized member: " + self.name

    def __getattribute__(self, name: str, /) -> Any:
        try:
            return super().__getattribute__(name)
        except AttributeError:
            raise GameState.IllegalStateException(name)

    # --- GameState ---
    def __init__(self):
        # Game State
        self.processing: ProcessState = ProcessState.CREATED

        # Game Window
        self.game_window_surface: pygame.Surface

        # UI Manager
        self.ui_manager: UIManager = UIManager(game_client.GAME_WINDOW_SIZE)

        # AudioFiltl Engine
        self.engine = GameEngine()

        # Clock
        self.delta_t = 0

        # Scene
        self.scene: game_client.scene.Scene

        # Game Score
        self.game_results: List[Dict[str, Any]] = []

    def set_window(self, width=game_client.GAME_WINDOW_WIDTH, height=game_client.GAME_WINDOW_HEIGHT):
        self.game_window_surface = pygame.display.set_mode((width, height))
        self.ui_manager.set_window(self.game_window_surface, pygame.Rect(0, 0, width, height))

    def set_scene(self, scene: game_client.scene.Scene):
        if scene is not None:
            self.scene = scene
            self.scene.enter(self)

    def switch_scene(self, scene: game_client.scene.Scene):
        self.scene.exit(self)
        self.ui_manager.elements.clear()
        self.set_scene(scene)

    def quit(self):
        self.scene.exit(self)
        pygame.event.post(pygame.Event(pygame.QUIT))

    def get_game_result(self):
        return None if len(self.game_results) == 0 else self.game_results[-1]
