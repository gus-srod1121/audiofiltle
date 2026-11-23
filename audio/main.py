from pathlib import Path

from test_client import TestClient as TestClient
from audio import AudioSample
from audio import AudioFilter
from assets import Assets
import time

DEFAULT_DEMO_SOUND = Assets.OriginalSounds.DYNAMIND


def promptConfirm(prompt: str):
    while True:
        choice = input(prompt + " (Y/N) ").strip().upper()
        if len(choice) < 1 or choice[0] == 'N':
            return False
        elif choice[0] == 'Y':
            return True

        print("You must answer with Y or N\n")


def prompt_num_input(prompt: str):
    while True:
        answer = input(prompt + " ")
        try:
            return int(answer)
        except ValueError:
            print("Answer must be a whole number")


def main():
    # READ SONG
    demo_sound = DEFAULT_DEMO_SOUND
    while True:
        choice = prompt_num_input(
            "Choose an original sound:\n"
            "(1) DYNAMIND - 9LANA\n"
            "(2) LA CUMBIA DE LOS VAQUEROS - BUKANO\n"
            "(3) CANCEL\n\n"
            "Your choice: "
        )
        if promptConfirm(f"\nYou chose ({choice}). Are you sure?"):
            match choice:
                case 1:
                    demo_sound = Assets.OriginalSounds.DYNAMIND
                case 2:
                    demo_sound = Assets.OriginalSounds.LA_CUMBIA_DE_LOS_VAQUEROS
                case 3:
                    return
            break

    print("\nReading original_sound file")

    sound_offset = prompt_num_input("Enter sound offset (be reasonable): ")

    original_sound = AudioSample.from_file(
        filepath=demo_sound,
        max_duration=4,
        volume=0.5,
        sample_rate=48000,
        offset=sound_offset
    )
    print("\nPlaying original clip")
    original_sound.play()

    f_c = prompt_num_input("\nEnter cutoff frequency: ")
    if f_c > 5000 or f_c <= 0:
        print("Cutoff frequency must be between (0, 500], defaulting to 880 (A5)")
        f_c = 880

    # LOW PASS
    print("\nApplying low-pass filter")
    lpf_sound = AudioFilter.apply_pass_filter(original_sound, f_c, AudioFilter.PassFilters.LOW_PASS)

    print("Playing low-pass version of clip")
    lpf_sound.play()

    # HIGH PASS
    print("\nApplying high-pass filter")
    hpf_sound = AudioFilter.apply_pass_filter(original_sound, f_c, AudioFilter.PassFilters.HIGH_PASS)

    print("Playing high-pass version of clip")
    hpf_sound.play()

    # FART CONVOLUTION
    print("\n\n\nCONVOLUTE WITH FART")
    fart_sfx = AudioSample.from_file(AudioFilter.ConvolutionPresets.ECHO_FART,
                                     max_duration=original_sound.duration)
    print("\nPlaying fart noise")
    fart_sfx.play()
    print("Playing original clip")
    original_sound.play()

    fart_conv_sound = AudioFilter.apply_convolution(original_sound, AudioFilter.ConvolutionPresets.ECHO_FART)
    fart_conv_sound.normalize()
    print("\nPlaying fart convolution")
    fart_conv_sound.play()
    time.sleep(1)

    # YODA CONVOLUTION
    print("\n\n\nCONVOLUTE WITH YODA")
    yoda_sfx = AudioSample.from_file(AudioFilter.ConvolutionPresets.LEGO_YODA_DEATH,
                                     max_duration=original_sound.duration)
    print("\nPlaying lego yoda death noise")
    yoda_sfx.play()
    print("Playing original clip")
    original_sound.play()

    yoda_conv_sound = AudioFilter.apply_convolution(original_sound, AudioFilter.ConvolutionPresets.LEGO_YODA_DEATH)
    yoda_conv_sound.normalize()
    print("\nPlaying yoda convolution")
    yoda_conv_sound.play()
    time.sleep(1)

    print("\n\n\nCONVOLUTE WITH SCREAM")
    scream_sfx = AudioSample.from_file(AudioFilter.ConvolutionPresets.FADING_SCREAM,
                                       max_duration=original_sound.duration)
    print("\nPlaying scream noise")
    scream_sfx.play()
    print("Playing original sound clip")
    original_sound.play()

    scream_conv_sound = AudioFilter.apply_convolution(original_sound, AudioFilter.ConvolutionPresets.FADING_SCREAM)
    scream_conv_sound.normalize()
    print("\nPlaying scream convolution")
    scream_conv_sound.play()
    time.sleep(1)


if __name__ == "__main__":
    main()
