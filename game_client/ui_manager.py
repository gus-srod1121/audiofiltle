from enum import Enum
from typing import Tuple

import pygame.event


class UIEvents(Enum):
    BUTTON_PRESSED = pygame.USEREVENT + 1


class UIManager:

    def __init__(self, container_size: Tuple[int, int]):
        self.container_size = container_size
        self.add_button()

    def add_button(
            self,
            text: str,
            position: Tuple[int, int],
            size: Tuple[int, int]
    ):
        pass
