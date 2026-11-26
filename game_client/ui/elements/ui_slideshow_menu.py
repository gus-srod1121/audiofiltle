from collections import deque
from typing import Iterable, Any, Tuple

import pygame

from game_client import ui
from game_client.ui import ui_manager
from game_client.ui.elements import UILabel
from game_client.ui.elements.ui_interfaces import UIElement, UIHoverable, UIClickable
from game_client.ui.ui_manager import get_theme


class UISlideshowMenu(UIElement):
    def __init__(
            self,
            options: Iterable[Tuple[str, Any]],
            label_text: str = "",
            **kwargs
    ):
        UIElement.__init__(self, kwargs.get("manager"), kwargs.get("rect"))

        # Data
        self.options = deque(options)

        # UI Setup
        self.elements = []
        self.theme = get_theme()
        self.background = pygame.Surface(self.rect.size)
        self.background.fill(self.theme["bg_normal"])

        # Menu caption
        self.label = ui.elements.UILabel(
            label_text,
            self.theme["caption_font_size"],
            rect=pygame.Rect(*self.rect.topleft, -1, -1),
            manager=self
        )
        label_size = self.label.rect.size

        # Left Button
        self.left_button = ui.elements.UIButton(
            text=" < ",
            rect=pygame.Rect(
                self.label.rect.left + self.theme["caption_value_offsetx"],
                self.label.rect.bottom + self.theme["caption_value_offsety"],
                - self.theme["button_paddingx"],
                -self.theme["button_paddingy"]
            ),
            use_rect=True,
            manager=self
        )

        # Menu Options
        option_lengths = tuple(map(
            lambda name: len(name),
            map(lambda option: option[0], options)
        ))
        longest_string = self.options[option_lengths.index(max(option_lengths))]
        self.option_label = ui.elements.UILabel(
            longest_string[0],
            self.theme["font_size"],
            rect=pygame.Rect(0, 0, -1, -1),
            manager=self
        )
        option_label_width: int = self.option_label.label.get_rect().width
        self._set_option_rect(self.option_label, option_label_width, )
        self.option_label.set_text(self.options[0][0])

        # Right Button
        self.right_button = ui.elements.UIButton(
            text=" > ",
            rect=pygame.Rect(
                self.option_label.rect.right,
                self.label.rect.bottom + self.theme["caption_value_offsety"],
                -self.theme["button_paddingx"],
                -self.theme["button_paddingy"]
            ),
            use_rect=True,
            manager=self
        )

    def process(self, event: pygame.Event):
        super().process(event)
        for element in self.elements:
            element.process(event)

        if event.type == ui.UI_PRESSED:
            print("Pressed")
            if event.element == self.left_button:
                self.options.rotate(-1)
                self.option_label.set_text(self.options[0][0])
                print("Left: " + self.options[0][0])
                print("Left -> : " + self.option_label.label_text)
            if event.element == self.right_button:
                self.options.rotate()
                self.option_label.set_text(self.options[0][0])
                print("Right: " + self.options[0][0])
                print("Right -> : " + self.option_label.label_text)

    def draw(self, surface: pygame.Surface):
        surface.blit(self.background, self.rect)
        for element in self.elements:
            element.draw(surface)

    def get_selected(self):
        return self.options[0][1]

    def _set_option_rect(self, label: UILabel, width: int):
        label.rect.width = width
        label.rect.left = self.left_button.rect.right
        label.rect.centery = self.left_button.rect.centery
