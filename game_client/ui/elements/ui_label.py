from typing import Tuple

import pygame

from game_client import ui
from game_client.ui import ui_manager
from game_client.ui.elements.ui_interfaces import UIElement, UIHoverable, UIClickable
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

        self.label_text = text
        self.label = (ui_manager.get_font(size, font_type)
                      .render(self.label_text, True, color=colour))

    def draw(self, surface: pygame.Surface):
        surface.blit(self.label, ui_manager.get_centered_pos(self.label.get_rect(), self.rect))
