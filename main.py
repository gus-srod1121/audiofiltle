from test_client import Client as TestClient
from audio import AudioSample
from audio import AudioFilter
from assets import Assets

def main():
    # READ SONG
    print("Reading song file")
    song = AudioSample.from_file(
        filepath="assets/og_songs/DYNAMIND_9Lana.mp3",
        max_duration=4,
        volume=0.5,
        sample_rate=48000,
        offset=30
    )
    print("Playing song clip")
    song.play()

    # LOW PASS
    print("Applying low-pass filter")
    f_c = 880 # A5
    lpf_song = AudioFilter.apply_pass_filter(song, f_c, AudioFilter.PassFilters.LOW_PASS)

    print("Playing low-pass song clip")
    lpf_song.play()

    # LOW PASS
    print("Applying high-pass filter")
    f_c = 880 # A5
    hpf_song = AudioFilter.apply_pass_filter(song, f_c, AudioFilter.PassFilters.HIGH_PASS)

    print("Playing high-pass song clip")
    hpf_song.play()

    print("Convolute with fart")
    fart_song = AudioFilter.apply_convolution(song, AudioFilter.ConvolutionPresets.ECHO_FART)
    fart_song.normalize()
    fart_song.play()

    print("Convolute with Yoda")
    yoda_song = AudioFilter.apply_convolution(song, AudioFilter.ConvolutionPresets.LEGO_YODA_DEATH)
    yoda_song.normalize()
    yoda_song.play()

    print("Convolute with Scream")
    yoda_song = AudioFilter.apply_convolution(song, AudioFilter.ConvolutionPresets.FADING_SCREAM)
    yoda_song.normalize()
    yoda_song.play()

if __name__ == "__main__":
    main()
