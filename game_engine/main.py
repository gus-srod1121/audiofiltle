import random
from assets import Assets
from game_engine import GameEngine
from audio import AudioFilter

def main():
    game_engine = GameEngine()

    random_sound_choice = random.choice(list(Assets.OriginalSounds))
    print(random_sound_choice)
    random_pass_filter = random.choice(list(AudioFilter.PassFilter))
    print(random_pass_filter)
    random_cutoff_frequency = random.randrange(400, 900, 50)
    print(random_cutoff_frequency)
    random_convolution_choice = random.choice(list(Assets.Convolution))
    print(random_convolution_choice)

    random_target = game_engine.generate_random_target_game_audio()

    print(random_target)
    pass

if __name__ == "__main__":
    main()