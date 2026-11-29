import numpy as np
import pygame

from audio.audio_sample import AudioSample

BACKGROUND_COLOR = (20, 20, 30)
GRID_COLOR = (50, 50, 70)
AXIS_COLOR = (200, 200, 210)
PLOT_COLOR = (80, 220, 140)
MARGIN_LEFT = 50
MARGIN_RIGHT = 15
MARGIN_TOP = 15
MARGIN_BOTTOM = 30


def frequency_domain_surface(
        audio_sample: AudioSample,
        size: tuple[int, int] = (800, 400),
        max_freq: float | None = None,
        min_db: float = -90.0,
) -> pygame.Surface:
    """Plots the frequency spectrum (magnitude in dB vs. Hz) of an audio sample onto a new pygame Surface."""
    width, height = size
    surface = pygame.Surface(size)
    surface.fill(BACKGROUND_COLOR)

    if not pygame.font.get_init():
        pygame.font.init()
    font = pygame.font.Font(None, 18)

    plot_rect = pygame.Rect(
        MARGIN_LEFT,
        MARGIN_TOP,
        width - MARGIN_LEFT - MARGIN_RIGHT,
        height - MARGIN_TOP - MARGIN_BOTTOM,
    )

    samples = np.asarray(audio_sample.samples, dtype=np.float64)
    if len(samples) == 0:
        pygame.draw.rect(surface, AXIS_COLOR, plot_rect, 1)
        return surface

    # Windowed FFT, scaled so a full-scale sine reads about 0 dB.
    window = np.hanning(len(samples))
    spectrum = np.abs(np.fft.rfft(samples * window)) / (np.sum(window) / 2)
    freqs = np.fft.rfftfreq(len(samples), d=1 / audio_sample.sample_rate)
    magnitude_db = np.clip(20 * np.log10(spectrum + 1e-12), min_db, 0)

    nyquist = audio_sample.sample_rate / 2
    max_freq = min(max_freq, nyquist) if max_freq else nyquist
    visible = freqs <= max_freq
    freqs, magnitude_db = freqs[visible], magnitude_db[visible]

    # Reduce to one point per pixel column (peak in each column) so long samples stay fast and readable.
    columns = np.minimum(((freqs / max_freq) * (plot_rect.width - 1)).astype(int), plot_rect.width - 1)
    column_db = np.full(plot_rect.width, min_db)
    np.maximum.at(column_db, columns, magnitude_db)

    # Grid and axis labels.
    for db in range(0, int(min_db) - 1, -20):
        y = plot_rect.bottom - round((db - min_db) / -min_db * plot_rect.height)
        pygame.draw.line(surface, GRID_COLOR, (plot_rect.left, y), (plot_rect.right, y))
        label = font.render(f"{db}", True, AXIS_COLOR)
        surface.blit(label, (plot_rect.left - label.get_width() - 5, y - label.get_height() // 2))

    for i in range(6):
        x = plot_rect.left + round(i / 5 * (plot_rect.width - 1))
        pygame.draw.line(surface, GRID_COLOR, (x, plot_rect.top), (x, plot_rect.bottom))
        freq_text = f"{max_freq * i / 5 / 1000:.1f}k" if max_freq >= 5000 else f"{max_freq * i / 5:.0f}"
        label = font.render(freq_text, True, AXIS_COLOR)
        surface.blit(label, (min(x - label.get_width() // 2, width - label.get_width()), plot_rect.bottom + 5))

    # Spectrum line.
    points = [
        (plot_rect.left + x, plot_rect.bottom - round((db - min_db) / -min_db * plot_rect.height))
        for x, db in enumerate(column_db)
    ]
    if len(points) > 1:
        pygame.draw.lines(surface, PLOT_COLOR, False, points)

    pygame.draw.rect(surface, AXIS_COLOR, plot_rect, 1)
    unit_label = font.render("dB / Hz", True, AXIS_COLOR)
    surface.blit(unit_label, (plot_rect.right - unit_label.get_width() - 5, plot_rect.top + 5))
    return surface
