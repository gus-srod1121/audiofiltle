import pygame

from game_client import ui
from game_client.ui import ui_manager
from game_client.ui.elements.ui_interfaces import UIElement, UIHoverable, UIClickable
from game_client.ui.ui_manager import get_theme


class UIButton(UIHoverable, UIClickable):
    def __init__(
            self,
            collide_rect: pygame.Rect | None = None,
            text: str = "",
            **kwargs
    ):
        UIElement.__init__(self, kwargs.get("manager"), kwargs.get("rect"))
        UIHoverable.__init__(self, collide_rect=collide_rect)
        UIClickable.__init__(self, use_rect=False)

        self.theme = get_theme()

        self.background = pygame.Surface(self.rect.size)
        self.background.fill(self.theme["bg_normal"])

        self.label_text = text
        self.label = (ui_manager.get_font(self.theme["button_font_size"])
                      .render(self.label_text, True, color=self.theme["button_label_colour"]))

    def process(self, event: pygame.Event):
        UIElement.process(self, event)
        UIHoverable.process(self, event)
        UIClickable.process(self, event)

        if event.type == ui.UI_HOVERED and event.element == self:
            self.background.fill(self.theme["bg_hover"])
        elif event.type == ui.UI_EXIT_HOVERED and event.element == self:
            self.background.fill(self.theme["bg_normal"])
        elif event.type == ui.UI_PRESSED and event.element == self:
            self.background.fill(self.theme["bg_active"])

    def draw(self, surface: pygame.Surface):
        surface.blit(self.background, self.rect)
        surface.blit(self.label, ui_manager.get_centered_pos(self.label.get_rect(), self.rect))
