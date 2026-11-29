import pygame

from game_client.ui import UI_PRESSED
from game_client.ui.elements import UIPickable, UIHoverable, UIElement, UIClickable


class UIPickableSurface(UIPickable, UIHoverable):
    def __init__(
            self,
            surface: pygame.Surface | None = None,
            **kwargs
    ):
        UIElement.__init__(self, kwargs.get("manager"), kwargs.get("rect"))
        UIClickable.__init__(self, collide_rect=kwargs.get("collide_rect"), use_rect=bool(kwargs.get("use_rect")))
        UIPickable.__init__(self, constrain=kwargs.get("constrain"))

        if surface: self.surface = surface

    def process(self, event: pygame.Event):
        UIPickable.process(self, event)
        UIHoverable.process(self, event)
        if event.type == UI_PRESSED and event.element == self:
            print("POOP")

    def draw(self, surface: pygame.Surface):
        surface.blit(self.surface, self.rect)
