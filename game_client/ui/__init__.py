from enum import IntFlag, auto

import pygame

"""
Attributes:
    element: the pressed element
"""
UI_PRESSED = pygame.event.custom_type()
UI_RELEASED = pygame.event.custom_type()

UI_HOVERED = pygame.event.custom_type()
UI_EXIT_HOVERED = pygame.event.custom_type()

"""
Attributes:
    element: the pressed element
    old: the previous value
    new: the new value
"""
UI_VALUE_CHANGED = pygame.event.custom_type()


"""
Attributes:
    element: the pressed element
    source: the original position
    destination: the position it was moved to
"""
UI_DRAGGED = pygame.event.custom_type()

class FontType(IntFlag):
    NORMAL = 0
    BOLD = auto()
    ITALIC = auto()


from . import elements