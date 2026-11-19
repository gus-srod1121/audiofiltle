from test_client import Client as TestClient
from audio import AudioSample
from audio import AudioFilter


def main():
    # READ SONG
    print("Reading song file")
    song = AudioSample.from_file(
        filepath="assets/og_songs/DYNAMIND_9Lana.mp3",
        max_duration=4,
        volume=0.5,
        sample_rate=48000,
    )
    print("Playing song clip")
    song.play()

    # LOW PASS
    print("Applying low-pass filter")
    f_c = 12000
    lpf_song = AudioFilter.apply_pass_filter(song, f_c, AudioFilter.PassFilters.LOW_PASS)

    print("Playing low-pass song clip")
    lpf_song.play()

    # client = TestClient()
    # client.run_game()


if __name__ == "__main__":
    main()
