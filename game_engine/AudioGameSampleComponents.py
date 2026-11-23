class AudioGameSampleComponents:
    original_sound: Path | str | None = None
    pass_filter_type: PassFilters | str | None = None
    cutoff_frequency: int | None = None
    convolution_sound: Path | str | None = None