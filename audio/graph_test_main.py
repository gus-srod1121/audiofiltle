"""Manual test for AudioFilter.add_noise, AudioFilter.change_pitch and frequency_domain_surface.

Run directly, or from the project root:  python -m audio.audio_test_main
"""
import sys
from pathlib import Path

# Make the project root importable when this file is run directly instead of with -m.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pygame
import sounddevice as sd

from assets import Assets
from audio import AudioFilter
from audio import AudioSample
from graph import frequency_domain_surface

TEST_DURATION = 5.0
PLAY_AUDIO = True


def main():
    original = AudioSample.from_file(Assets.OriginalSounds.DYNAMIND, max_duration=TEST_DURATION, volume=1)

    white_noise = AudioFilter.add_noise(original, noise_level=0.3, noise_type=AudioFilter.NoiseTypes.WHITE)
    pink_noise = AudioFilter.add_noise(original, noise_level=0.3, noise_type=AudioFilter.NoiseTypes.PINK)
    pitch_up = AudioFilter.change_pitch(original, semitones=5)
    pitch_down = AudioFilter.change_pitch(original, semitones=-5)

    # Sanity checks.
    assert len(white_noise.samples) == len(original.samples)
    assert not np.allclose(white_noise.samples, original.samples)
    assert len(pitch_up.samples) == len(original.samples)
    assert len(pitch_down.samples) == len(original.samples)
    print("Sanity checks passed.")

    results = [
        ("Original", original),
        ("White noise", white_noise),
        ("Pink noise", pink_noise),
        ("Pitch +5", pitch_up),
        ("Pitch -5", pitch_down),
    ]

    # Only init what is needed; pygame.init() also starts pygame's mixer, which can grab the audio device.
    pygame.display.init()
    pygame.font.init()
    plot_size = (600, 300)
    columns = 2
    rows = (len(results) + columns - 1) // columns
    title_height = 22
    screen = pygame.display.set_mode((plot_size[0] * columns, (plot_size[1] + title_height) * rows))
    pygame.display.set_caption("Audio filter test - click a plot to play it")
    font = pygame.font.Font(None, 24)

    surfaces = [frequency_domain_surface(sample, size=plot_size, max_freq=8000) for _, sample in results]

    screen.fill((0, 0, 0))
    for i, ((name, _), surface) in enumerate(zip(results, surfaces)):
        x = (i % columns) * plot_size[0]
        y = (i // columns) * (plot_size[1] + title_height)
        screen.blit(font.render(name, True, (255, 255, 255)), (x + 8, y + 3))
        screen.blit(surface, (x, y + title_height))
    pygame.display.flip()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and PLAY_AUDIO:
                col = event.pos[0] // plot_size[0]
                row = event.pos[1] // (plot_size[1] + title_height)
                index = row * columns + col
                if index < len(results):
                    print(f"Playing: {results[index][0]}")
                    sd.stop()
                    results[index][1].play(blocking=False)
    sd.stop()
    pygame.quit()


if __name__ == "__main__":
    main()