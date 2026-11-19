import pygame

from game_client import game_state


class Scene:
    def __init__(self, state: game_state.GameState):
        pass

    def enter(self, state: game_state.GameState):
        pass

    def exit(self, state: game_state.GameState):
        pass

    def input(self, state: game_state.GameState):
        pass

    def process(self, state: game_state.GameState):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                state.processing = game_state.ProcessState.QUIT
                break
            state.ui_manager.process_events(event)
            self.handle_event(state, event)
        state.ui_manager.update(state.delta_t)

    def handle_event(self, state: game_state.GameState, event):
        pass

    def display(self, state: game_state.GameState):
        pass
