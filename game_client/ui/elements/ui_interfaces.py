from abc import ABC, abstractmethod
from typing import Tuple

import pygame
from pygame.constants import MOUSEMOTION

from game_client import ui
from game_client.ui import ui_manager


class UIElement(ABC):
    def __init__(self, manager: ui_manager.UIManager | None = None,
                 rect: pygame.Rect | None = None,
                 container: pygame.Surface | None = None):
        if manager:
            self.manager: ui_manager.UIManager = manager
            self.manager.elements.append(self)
        if rect: self.rect: pygame.Rect = rect
        self.container: pygame.Surface | None = container

    def process(self, event: pygame.Event):
        pass

    @abstractmethod
    def draw(self, surface: pygame.Surface):
        pass


class UIHoverable(UIElement, ABC):
    def __init__(
            self,
            collide_rect: pygame.Rect | None = None,
            use_rect: bool | None = True,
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
        if event.type != pygame.MOUSEMOTION:
            return
        colliding = self.collide_rect.collidepoint(*event.pos)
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
        super().__init__(kwargs.get("manager"), rect=kwargs.get("rect"))
        self.pressed = False

        if use_rect:
            self.collide_rect = collide_rect if collide_rect else self.rect
        else:
            if collide_rect: self.collide_rect = collide_rect

    def process(self, event: pygame.Event):
        super().process(event)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.rect.collidepoint(*event.pos):
                self.on_click()
        if event.type == pygame.MOUSEBUTTONUP:
            if self.pressed and event.button == 1:
                self.on_release()

    def on_click(self):
        pygame.event.post(pygame.Event(ui.UI_PRESSED, {"element": self}))
        print("poop")
        self.pressed = True

    def on_release(self):
        pygame.event.post(pygame.Event(ui.UI_RELEASED, {"element": self}))
        self.pressed = False


class UIPickable(UIClickable, ABC):
    def __init__(
            self,
            constrain: pygame.Rect | None = None,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.constrain: pygame.Rect | None = constrain

    def process(self, event: pygame.Event):
        super().process(event)
        if self.pressed and event.type == MOUSEMOTION:
            self.on_move(event.pos)

    def on_click(self):
        super().on_click()
        self.on_move(pygame.mouse.get_pos())

    def on_move(self, new_position: Tuple[int, int]):
        pygame.event.post(pygame.Event(ui.UI_DRAGGED, {
            "element": self,
            "source": self.rect.center,
            "destination": new_position
        }))
        self.collide_rect.center = new_position
        if self.constrain and not self.constrain.contains(self.collide_rect):
            self.collide_rect.clamp_ip(self.constrain)
            self.rect.center = self.collide_rect.center

    def force_grab(self):
        self.on_click()


class UIData(UIElement, ABC):
    @abstractmethod
    def get_value(self):
        pass
