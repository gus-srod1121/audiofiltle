"""
AudioFiltle game entry point and manager.
"""
from typing import TypeVar

import pygame

import game_client
from game_client.scene import Scene
from game_client.scenes import SCENES, NullScene
from game_client import game_state


class GameManager:
    def __init__(self):

        self.state = None

    def init(self):
        pygame.init()

        self.state = game_state.GameState()

        # Game Window Setup
        pygame.display.set_caption("AudioFiltl")
        self.state.set_window()

        # Default Scene
        self.state.set_scene(NullScene(self.state))

        self.state.processing = game_state.ProcessState.INITIALIZED

    def run(self, initial_scene: type[Scene] = SCENES.MAIN_MENU):
        # Choose Scene
        self.state.switch_scene(initial_scene(self.state))

        # Clock
        clock = pygame.time.Clock()

        # Start Loop
        self.state.processing = game_state.ProcessState.RUNNING
        while self.state.processing == game_state.ProcessState.RUNNING:
            # Delta Time
            self.state.delta_t = clock.tick(game_client.FPS)

            # Process
            self.input()
            self.process()
            if self.state.processing == game_state.ProcessState.QUIT:
                break
            self.display()

    def input(self):
        pass

    def process(self):
        self.state.scene.process(self.state)

    def display(self):
        self.state.scene.display(self.state)
        pygame.display.update()
