from pathlib import Path
from enum import StrEnum


class Assets:
    class Convolution(StrEnum):
        FART_REVERB_NOISE = str(Path(__file__).parent / "convolution_fx" / "fart-with-echo-and-reverb.mp3")
        FADING_SCREAM_RESPONSE = str(Path(__file__).parent / "convolution_fx" / "fading-scream-response.mp3")
        LONG_DETUNED_SPACE_RESPONSE = str(Path(__file__).parent / "convolution_fx" / "long-detuned-space-response.mp3")
        LARGE_SPRING_REVERB_RESPONSE = str(
            Path(__file__).parent / "convolution_fx" / "large-spring-reverb-response.mp3")
        STONE_WALL_BEDROOM_RESPONSE = str(Path(__file__).parent / "convolution_fx" / "stone-wall-bedroom-response.mp3")
        VINTAGE_PAD_RESPONSE = str(Path(__file__).parent / "convolution_fx" / "vintage-pad-response.mp3")

    class OriginalSounds(StrEnum):
        DYNAMIND = str(Path(__file__).parent / "original_sounds" / "DYNAMIND_9Lana.mp3")
        LA_CUMBIA_DE_LOS_VAQUEROS = str(
            Path(__file__).parent / "original_sounds" / "LA_CUMBIA_DE_LOS_VAQUEROS_Bukano.mp3")
        BAILANDO_BACHATA = str(Path(__file__).parent / "original_sounds" / "BAILANDO_BACHATA_Chayanne.mp3")
        AM_I_DREAMING = str(Path(__file__).parent / "original_sounds" / "AM_I_DREAMING_MetroBoomin.mp3")

    class Images(StrEnum):
        SQUARE_BUTTON_UP = str(Path(__file__).parent / "images" / "SquareRoundedButtonUp.png")
        SQUARE_BUTTON_HOVERED = str(Path(__file__).parent / "images" / "SquareRoundedButtonHovered.png")
        SQUARE_BUTTON_ACTIVE = str(Path(__file__).parent / "images" / "SquareRoundedButtonActive.png")

        LONG_BUTTON_UP = str(Path(__file__).parent / "images" / "LongRoundedButtonUp.png")
        LONG_BUTTON_HOVERED = str(Path(__file__).parent / "images" / "LongRoundedButtonHovered.png")
        LONG_BUTTON_ACTIVE = str(Path(__file__).parent / "images" / "LongRoundedButtonActive.png")

    class Fonts(StrEnum):
        FRANKLIN_NORMAL = str(Path(__file__).parent / "fonts" / "franklin-normal.ttf")
