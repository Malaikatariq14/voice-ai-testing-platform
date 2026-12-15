import sounddevice as sd
import soundfile as sf

duration = 5
sample_rate = 16000
filename = "error_handled_recording.wav"

try:
    # Check microphone
    device = sd.query_devices(kind="input")

    if device["max_input_channels"] < 1:
        raise RuntimeError("No microphone input available!")

    print("Microphone detected:", device["name"])

    # Check recording settings
    sd.check_input_settings(
        channels=1,
        samplerate=sample_rate
    )

    print("Recording started... Speak now!")

    # Record audio
    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1
    )

    sd.wait()

    # Save recording
    sf.write(filename, audio, sample_rate)

    print("Recording saved successfully!")

except sd.PortAudioError as error:
    print("Audio device or recording error:", error)

except RuntimeError as error:
    print("Microphone error:", error)

except Exception as error:
    print("Unexpected error:", error)