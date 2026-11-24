from pathlib import Path
from enum import Enum

class Assets:
    class Convolution(str, Enum):
        FART_REVERB_NOISE = str(Path(__file__).parent / "convolution_fx" / "fart-with-echo-and-reverb.mp3")
        LEGO_YODA_DEATH = str(Path(__file__).parent / "convolution_fx" / "lego-yoda-death-sound.mp3")
        FADING_SCREAM = str(Path(__file__).parent / "convolution_fx" / "fading-scream.mp3")
        LONG_BRAIN_FART = str(Path(__file__).parent / "convolution_fx" / "long-brain-fart.mp3")
    class OriginalSounds(str, Enum):
        DYNAMIND = str(Path(__file__).parent / "original_sounds" / "DYNAMIND_9Lana.mp3")
        LA_CUMBIA_DE_LOS_VAQUEROS = str(Path(__file__).parent / "original_sounds" / "LA_CUMBIA_DE_LOS_VAQUEROS_Bukano.mp3")
