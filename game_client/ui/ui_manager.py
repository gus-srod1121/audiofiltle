from tkinter.font import BOLD
from typing import Tuple, List, Callable, Dict, Any

import pygame.event
from pygame import Font
from pygame.sysfont import SysFont

from assets import Assets
from game_client import ui


def get_theme():
    return {
        "font_name": Assets.Fonts.FRANKLIN_NORMAL,
        "sysfont_name": "Arial",
        "font_size": 18,
        "h1_font_size": 36,
        "title_font_size": 60,
        "button_font_size": 24,

        "button_label_colour": pygame.Color.from_hex("#0235ff"),

        "bg_window": pygame.Color.from_hex("#eeffff"),

        "bg_normal": pygame.Color.from_hex("#90c3d5"),
        "bg_hover": pygame.Color.from_hex("#8fa0b2"),
        "bg_active": pygame.Color.from_hex("#a0b0c0")
    }


def get_font(
        size: int,
        font_type: ui.FontType = ui.FontType.NORMAL,
        custom_font: bool = False):
    if custom_font:
        return Font(str(get_theme()["font_name"]), size)
    return SysFont(get_theme()["sysfont_name"], size, font_type & ui.FontType.BOLD, font_type & ui.FontType.ITALIC)


def get_centered_pos(inner: pygame.Rect, container: pygame.Rect):
    return container.centerx - inner.width / 2, container.centery - inner.height / 2


class UIManager:

    def __init__(
            self,
            window: pygame.Surface | None = None, window_rect: pygame.Rect | None = None,
            theme: Dict[str, Any] | None = None
    ):
        self.window = window
        self.win_size = window_rect

        self.theme = theme if theme else get_theme()

        self.elements: List[ui.element.UIElement] = []

    def set_window(
            self,
            window: pygame.Surface,
            window_rect: pygame.Rect | None = None
    ):
        self.window = window
        if window_rect is None:
            self.win_size = window.get_rect()

    def update(self, *args, **kwargs):
        pass

    def process_events(self, event: pygame.Event):
        for element in self.elements:
            element.process(event)

    def draw_ui(self):
        for element in self.elements:
            element.draw(self.window)
