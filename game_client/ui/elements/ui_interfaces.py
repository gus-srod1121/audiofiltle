from abc import ABC, abstractmethod

import pygame

from game_client import ui
from game_client.ui import ui_manager


class UIElement(ABC):
    def __init__(self, manager: ui_manager.UIManager | None = None, rect: pygame.Rect | None = None):
        if manager:
            self.manager = manager
            self.manager.elements.append(self)
        if rect: self.rect = rect

    def process(self, event: pygame.Event):
        pass

    @abstractmethod
    def draw(self, surface: pygame.Surface):
        pass


class UIHoverable(UIElement, ABC):
    def __init__(
            self,
            collide_rect: pygame.Rect | None = None,
            use_rect: bool = True,
            **kwargs
    ):
        super().__init__(kwargs.get("manager"), kwargs.get("rect"))
        if use_rect:
            self.collide_rect = collide_rect if collide_rect else self.rect
        else:
            if collide_rect: self.collide_rect = collide_rect

        self.hovering = False

    def process(self, event: pygame.Event):
        super().process(event)
        colliding = self.collide_rect.collidepoint(*pygame.mouse.get_pos())
        print(self.hovering, colliding)
        if self.hovering:
            if not colliding:
                self.hovering = False
                self.on_exit_hover()
        else:
            if colliding:
                self.hovering = True
                self.on_hover()

    def on_hover(self):
        pygame.event.post(pygame.Event(ui.UI_HOVERED, {"element": self}))

    def on_exit_hover(self):
        pygame.event.post(pygame.Event(ui.UI_EXIT_HOVERED, {"element": self}))


class UIClickable(UIElement, ABC):
    def __init__(
            self,
            collide_rect: pygame.Rect | None = None,
            use_rect: bool = True,
            **kwargs
    ):
        super().__init__(kwargs.get("manager"), kwargs.get("rect"))
        if use_rect:
            self.collide_rect = collide_rect if collide_rect else self.rect
        else:
            if collide_rect: self.collide_rect = collide_rect

    def process(self, event: pygame.Event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(*pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
                self.on_click()

    def on_click(self):
        pygame.event.post(pygame.Event(ui.UI_PRESSED, {"element": self}))
