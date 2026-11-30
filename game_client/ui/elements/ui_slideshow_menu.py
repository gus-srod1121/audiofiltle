from collections import deque
from typing import Iterable, Any, Tuple

import pygame

from assets import Assets
from game_client import ui
from game_client.ui.elements import UILabel, UIData
from game_client.ui.ui_manager import get_theme
from game_client.ui.ui_resources import UIResources


class UISlideshowMenu(UIData):
    def __init__(
            self,
            options: Iterable[Tuple[str, Any]],
            label_text: str = "",
            **kwargs
    ):
        super().__init__(kwargs.get("manager"), kwargs.get("rect"))

        # Data
        self.options = deque(options)

        # UI Setup
        self.elements = []
        self.theme = get_theme()

        # Menu caption
        self.label = ui.elements.UILabel(
            label_text,
            self.theme["caption_font_size"],
            rect=pygame.Rect(*self.rect.topleft, -1, -1),
            manager=self
        )

        # Left Button
        self.left_button = ui.elements.UIImageButton(
            button_up=UIResources.SquareRoundedButton.UP,
            button_hovered=UIResources.SquareRoundedButton.HOVERED,
            button_active=UIResources.SquareRoundedButton.ACTIVE,
            text=" < ",
            rect=pygame.Rect(
                self.label.rect.left + self.theme["caption_value_offsetx"],
                self.label.rect.bottom + self.theme["caption_value_offsety"],
                self.theme["button_size"],
                self.theme["button_size"]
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
        self._set_option_rect(self.option_label, option_label_width)
        self.option_label.set_text(self.options[0][0])

        # Right Button
        self.right_button = ui.elements.UIImageButton(
            button_up=UIResources.SquareRoundedButton.UP,
            button_hovered=UIResources.SquareRoundedButton.HOVERED,
            button_active=UIResources.SquareRoundedButton.ACTIVE,
            text=" > ",
            rect=pygame.Rect(
                self.option_label.rect.right + self.theme["item_margins"],
                self.label.rect.bottom + self.theme["caption_value_offsety"],
                self.theme["button_size"],
                self.theme["button_size"]
            ),
            use_rect=True,
            manager=self
        )

    def process(self, event: pygame.Event):
        super().process(event)
        for element in self.elements:
            element.process(event)

        if event.type == ui.UI_PRESSED:
            if event.element == self.left_button:
                self.shift_value(1)
            if event.element == self.right_button:
                self.shift_value(-1)

    def draw(self, surface: pygame.Surface):
        for element in self.elements:
            element.draw(surface)

    def shift_value(self, shift: int):
        event_values = {
            "element": self,
            "old": self.options[0],
            "new": None
        }
        self.options.rotate(shift)
        self.option_label.set_text(self.options[0][0])
        event_values["new"] = self.options[0]
        pygame.event.post(pygame.Event(ui.UI_VALUE_CHANGED, event_values))

    def get_value(self):
        return self.options[0][1]

    def _set_option_rect(self, label: UILabel, width: int):
        label.rect.width = width
        label.rect.left = self.left_button.rect.right + self.theme["item_margins"]
        label.rect.centery = self.left_button.rect.centery
