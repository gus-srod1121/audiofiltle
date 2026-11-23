from pathlib import Path


class Assets:
    class Convolution:
        FART_REVERB_NOISE = Path(__file__).parent / "convolution_fx" / "fart-with-echo-and-reverb.mp3"
        LEGO_YODA_DEATH = Path(__file__).parent / "convolution_fx" / "lego-yoda-death-sound.mp3"
        FADING_SCREAM = Path(__file__).parent / "convolution_fx" / "fading-scream.mp3"
        LONG_BRAIN_FART = Path(__file__).parent / "convolution_fx" / "long-brain-fart.mp3"

    class OriginalSounds:
        DYNAMIND = Path(__file__).parent / "original_sounds" / "DYNAMIND_9Lana.mp3"
        LA_CUMBIA_DE_LOS_VAQUEROS = Path(__file__).parent / "original_sounds" / "LA_CUMBIA_DE_LOS_VAQUEROS_Bukano.mp3"

    class Fonts:
        FRANKLIN_NORMAL = Path(__file__).parent / "fonts" / "franklin-normal.ttf"

