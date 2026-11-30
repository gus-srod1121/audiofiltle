import pygame

from assets import Assets
from game_client import ui
from game_client.ui import ui_manager
from game_client.ui.elements import UIButton
from game_client.ui.elements.ui_interfaces import UIElement, UIHoverable, UIClickable
from game_client.ui.ui_manager import get_theme


class UIImageButton(UIButton):
    def __init__(
            self,
            button_up: pygame.Surface | None,
            button_hovered: pygame.Surface | None = None,
            button_active: pygame.Surface | None = None,
            **kwargs
    ):
        UIButton.__init__(
            self,
            collide_rect=kwargs.get("collide_rect"),
            text=kwargs.get("text") or "",
            use_rect=kwargs.get("use_rect"),
            manager=kwargs.get("manager"), rect=kwargs.get("rect"))

        self.theme = get_theme()

        self.elements = []

        # Images
        if button_up: self.button_up = button_up
        if button_hovered:
            self.button_hovered = button_hovered
        else:
            self.button_hovered = self.button_up
        if button_active:
            self.button_active = button_active
        else:
            self.button_active = self.button_hovered

        self.background = ui.elements.UIImage(
            image=self.button_up,
            rect=self.rect,
            use_rect=True,
            manager=self
        )

    def process(self, event: pygame.Event):
        UIButton.process(self, event)

    def draw(self, surface: pygame.Surface):
        for element in self.elements:
            element.draw(surface)
        surface.blit(self.label, ui_manager.get_centered_pos(self.label.get_rect(), self.rect))

    def on_ui_hovered(self, _: pygame.Event):
        self.background.set_image(self.button_hovered)

    def on_ui_exit_hovered(self, _: pygame.Event):
        self.background.set_image(self.button_up)

    def on_ui_pressed(self, _: pygame.Event):
        self.background.set_image(self.button_active)
