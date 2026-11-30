from typing import Tuple

import pygame

from game_client import ui
from game_client.ui.elements import UIData, UIHoverable, UIClickable, UIPickableSurface
from game_client.ui.ui_manager import get_theme


class UISlider(UIData, UIClickable, UIHoverable):
    CHANGE_THRESHOLD = 0.01

    def __init__(
            self,
            values_range: Tuple[float, float] = (0, 1),
            label_text: str = "",
            round_to: int = 1,
            suffix: str = "",
            **kwargs
    ):
        UIData.__init__(self, kwargs.get("manager"), kwargs.get("rect"))
        UIClickable.__init__(self, use_rect=True)
        UIHoverable.__init__(self)

        # Data
        self.range = values_range
        self._distance = self.range[1] - self.range[0]

        self.round_to = round_to
        self.suffix = suffix

        # State
        self.slider_percent = 0.5

        # UI Setup
        self.elements = []
        self.theme = get_theme()

        # Label
        caption_rect = pygame.Rect(*self.rect.topleft, -1, -1)
        self.label = ui.elements.UILabel(
            label_text,
            self.theme["caption_font_size"],
            rect=caption_rect,
            manager=self
        )
        self.label.rect.left = self.rect.left

        # Background
        self.slider_rect = pygame.Rect(0, 0, self.rect.width, 40)
        self.slider_rect.centerx = self.rect.centerx + self.theme["caption_value_offsetx"]
        self.slider_rect.bottom = self.rect.bottom
        self.background = pygame.Surface(self.slider_rect.size)
        self.background.fill(self.theme["bg_form"])

        # Slider Bar
        self.constrain_rect = self.slider_rect.copy()
        self.constrain_rect.height = 2
        self.constrain_rect.centery = self.slider_rect.bottom - self.theme["button_paddingy"]
        self.constrain_rect.centerx = self.slider_rect.centerx

        # Bar
        self.bar_rect = self.constrain_rect.scale_by(1, 4)
        self.bar = pygame.Surface(self.bar_rect.size)
        self.bar.fill(self.theme["bg_normal"])

        # Slider Knob
        slider_rect = pygame.Rect(0, 0, self.theme["slider_knob_size"], 2 * self.theme["slider_knob_size"])
        slider_rect.center = self.constrain_rect.center

        self.knob_image = pygame.Surface(slider_rect.size)
        self.knob_image.fill(self.theme["slider_knob_colour"])

        collider = slider_rect.copy()
        collider.height = self.constrain_rect.height
        collider.center = self.constrain_rect.center
        self.slider_knob: ui.elements.UIPickableSurface = UIPickableSurface(
            surface=self.knob_image,
            constrain=self.constrain_rect,
            manager=self,
            rect=slider_rect,
            collide_rect=collider,
            use_rect=False
        )

        # Current Value Label
        value_rect = pygame.Rect(0, 0, self.rect.width, -1)
        value_rect.centerx = self.slider_rect.centerx
        value_rect.top = self.slider_rect.top + self.theme["button_paddingy"]
        self.value_label = ui.elements.UILabel(
            self._get_str_value(),
            self.theme["caption_font_size"],
            rect=value_rect,
            colour=self.theme["contrast_colour"],
            manager=self
        )

    def process(self, event: pygame.Event):
        super().process(event)
        for element in self.elements:
            element.process(event)

        if event.type == ui.UI_HOVERED:
            if event.element == self:
                self.bar.fill(self.theme["bg_hover"])
        if event.type == ui.UI_EXIT_HOVERED:
            if event.element == self:
                self.bar.fill(self.theme["bg_normal"])
        if event.type == ui.UI_PRESSED:
            if event.element == self:
                self.slider_knob.force_grab()
        if event.type == ui.UI_DRAGGED:
            if event.element == self.slider_knob:
                self.set_value()

    def draw(self, surface: pygame.Surface):
        surface.blit(self.background, self.slider_rect)
        surface.blit(self.bar, self.bar_rect)
        for element in self.elements:
            element.draw(surface)

    def set_value(self):
        slider_percent = self.calculate_slider_percent()
        if abs(slider_percent - self.slider_percent) < UISlider.CHANGE_THRESHOLD:
            return
        event_values = {
            "element": self,
            "old": self.slider_percent,
            "new": slider_percent
        }
        self.slider_percent = slider_percent
        self.value_label.set_text(self._get_str_value())
        pygame.event.post(pygame.Event(ui.UI_VALUE_CHANGED, event_values))

    def get_value(self):
        return round(self.slider_percent * self._distance + self.range[0], self.round_to)

    def calculate_slider_percent(self):
        return (self.slider_knob.rect.left - self.slider_knob.constrain.left) / (
                self.slider_knob.constrain.width - self.slider_knob.rect.width)

    def _get_str_value(self):
        return str(self.get_value()) + f" {self.suffix}" if self.suffix != "" else str(self.get_value())
