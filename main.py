from test_client import Client as TestClient
from audio import AudioSample


def main():
    song = AudioSample.from_file(
        filepath="assets/og_songs/DYNAMIND_9Lana.mp3",
        max_duration=4,
        volume=0.5,
        sample_rate=48000,
    )
    song.play()

    # client = TestClient()
    # client.run_game()


if __name__ == "__main__":
    main()
