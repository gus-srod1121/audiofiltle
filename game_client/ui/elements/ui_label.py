from typing import Tuple

import pygame

from game_client import ui
from game_client.ui import ui_manager
from game_client.ui.elements.ui_interfaces import UIElement
from game_client.ui.ui_manager import get_theme


class UILabel(UIElement):
    def __init__(
            self,
            text: str,
            size: int = 18,
            font_type: ui.FontType = ui.FontType.NORMAL,
            colour: pygame.Color | Tuple[int, int, int] = pygame.Color(0, 0, 0),
            **kwargs
    ):
        UIElement.__init__(self, kwargs.get("manager"), kwargs.get("rect"))

        self.theme = get_theme()

        self.size = size
        self.font_type = font_type
        self.colour = colour

        self.label_text = text
        self.font = ui_manager.get_font(size, font_type)
        self.label: pygame.Surface
        self.set_text(self.label_text)

        if self.rect.height < 0:
            self.rect.height = self.label.get_height() + 2 * abs(self.rect.height)
        if self.rect.width < 0:
            self.rect.width = self.label.get_width() + 2 * abs(self.rect.width)

    def draw(self, surface: pygame.Surface):
        surface.blit(self.label, ui_manager.get_centered_pos(self.label.get_rect(), self.rect))

    def set_text(self, text: str):
        self.label_text = text
        self.label = self.font.render(text, True, color=self.colour)
