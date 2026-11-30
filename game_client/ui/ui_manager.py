from typing import List, Dict, Any, Callable

import pygame.event
from pygame import Font
from pygame.sysfont import SysFont

from assets import Assets
from game_client import ui, GAME_WINDOW_WIDTH
from game_client.ui.ui_resources import init_ui_resources, UIResources


def get_theme():
    return {
        "font_name": Assets.Fonts.FRANKLIN_NORMAL,
        "sysfont_name": "Arial",

        "font_size": 12,
        "h1_font_size": 24,
        "caption_font_size": 18,
        "title_font_size": 60,
        "button_font_size": 24,

        "button_label_colour": pygame.Color.from_hex("#0235ff"),
        "contrast_colour": pygame.Color("#B0F3F5"),

        "bg_window": pygame.Color.from_hex("#eeffff"),

        "bg_form": pygame.Color(140, 90, 21),

        "bg_normal": pygame.Color.from_hex("#90c3d5"),
        "bg_hover": pygame.Color.from_hex("#8fa0b2"),
        "bg_active": pygame.Color.from_hex("#a0b0c0"),

        "lose_colour": pygame.Color(163, 100, 33),
        "win_colour": pygame.Color(63, 200, 99),

        "slider_knob_size": 10,
        "slider_knob_colour": pygame.Color(110, 100, 115),

        "button_padding": 5,
        "button_paddingx": 5,
        "button_paddingy": 2,
        "button_size": 30,

        "menu_button_paddingx": 20,
        "menu_button_paddingy": 10,
        "container_padding": 20,
        "item_margins": 10,

        "caption_value_offsetx": 5,
        "caption_value_offsety": 4,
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

def get_scaled_button(button: pygame.Surface, scale: float = 1):
    factor = button.width // GAME_WINDOW_WIDTH * 0.15 * scale
    return pygame.transform.scale_by(UIResources.LongRoundedButton.UP, factor)

def create_next_element(element_factory: Callable[[object, Any, pygame.Rect], pygame.Rect]):
    def wrapper(self, state, form_rect: pygame.Rect):
        prev_rect = form_rect
        _form_rect = prev_rect.copy()
        _form_rect.top = prev_rect.bottom
        return element_factory(self, state, _form_rect)

    return wrapper

def create_slider(element_factory: Callable[[object, Any, pygame.Rect], pygame.Rect]):
    def wrapper(self, state, form_rect: pygame.Rect):
        theme = get_theme()
        slider_rect = form_rect.copy()
        slider_rect.height = 70
        slider_rect = element_factory(self, state, slider_rect)
        form_rect.bottom = slider_rect.bottom + theme["item_margins"]
        return form_rect

    return create_next_element(wrapper)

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

        self.event_cache = []

    def set_window(
            self,
            window: pygame.Surface,
            window_rect: pygame.Rect | None = None
    ):
        self.window = window
        if window_rect is None:
            self.win_size = window.get_rect()
        init_ui_resources()

    def update(self, *args, **kwargs):
        self.event_cache.clear()

    def process_events(self, event: pygame.Event):
        if event in self.event_cache: return
        self.event_cache.append(event)
        for element in self.elements:
            element.process(event)

    def draw_ui(self):
        for element in self.elements:
            element.draw(element.container if element.container else self.window)
