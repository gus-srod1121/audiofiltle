import pygame

from assets import Assets


class UIResources:
    class SquareRoundedButton:
        UP: pygame.Surface
        HOVERED: pygame.Surface
        ACTIVE: pygame.Surface

    class LongRoundedButton:
        UP: pygame.Surface
        HOVERED: pygame.Surface
        ACTIVE: pygame.Surface


def init_ui_resources():
    UIResources.SquareRoundedButton.UP = pygame.image.load(Assets.Images.SQUARE_BUTTON_UP).convert_alpha()
    UIResources.SquareRoundedButton.HOVERED = pygame.image.load(Assets.Images.SQUARE_BUTTON_HOVERED).convert_alpha()
    UIResources.SquareRoundedButton.ACTIVE = pygame.image.load(Assets.Images.SQUARE_BUTTON_ACTIVE).convert_alpha()

    UIResources.LongRoundedButton.UP = pygame.image.load(Assets.Images.LONG_BUTTON_UP).convert_alpha()
    UIResources.LongRoundedButton.HOVERED = pygame.image.load(Assets.Images.LONG_BUTTON_HOVERED).convert_alpha()
    UIResources.LongRoundedButton.ACTIVE = pygame.image.load(Assets.Images.LONG_BUTTON_ACTIVE).convert_alpha()
