from asyncio import selector_events
from typing import Tuple

import pygame

from game_client.ui import ui_manager
from game_client.ui.elements.ui_interfaces import UIElement
from game_client.ui.ui_manager import get_theme


class UIImage(UIElement):
    def __init__(
            self,
            image: pygame.Surface,
            size: Tuple[int, int] | None = None,
            use_rect: bool = False,
            **kwargs
    ):
        UIElement.__init__(self, kwargs.get("manager"), kwargs.get("rect"))

        self.theme = get_theme()

        self.size = size
        self.use_rect = use_rect

        self.image: pygame.Surface
        self.set_image(image)

    def draw(self, surface: pygame.Surface):
        surface.blit(self.image, ui_manager.get_centered_pos(self.image.get_rect(), self.rect))

    def set_image(self, image: pygame.Surface):
        if self.size:
            scale_width = self.size[0] / image.width if self.size[0] > -1 else 1
            scale_height = self.size[1] / image.height if self.size[1] > -1 else 1
            self.image = pygame.transform.scale_by(image, (scale_width, scale_height))
        elif self.use_rect:
            scale_width = self.rect.width / image.width
            scale_height = self.rect.height / image.height
            self.image = pygame.transform.scale_by(image, (scale_width, scale_height))
        else:
            self.image = image
