from scipy.io.wavfile import write
import sounddevice as sd


def mic():
    fs = 44100
    seconds = 15
    myrecording = sd.rec(int(seconds * fs), samplerate=fs, channels=2)
    sd.wait()
    with open("recording.wav", 'a') as filepath:
        write(filepath, fs, myrecording)


if __name__ == "__main__":
    mic()