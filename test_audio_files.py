import os
import soundfile as sf

audio_files = [
    "recording.wav",
    "recording.flac",
    "recording_8000hz.wav",
    "error_handled_recording.wav",
    "chunk_1.wav",
    "chunk_2.wav",
    "chunk_3.wav",
    "chunk_4.wav",
    "chunk_5.wav"
]

print("Final Audio Files Testing")
print("-------------------------")

for filename in audio_files:
    if os.path.exists(filename):
        try:
            audio, sample_rate = sf.read(filename)

            print(
                f"{filename}: PASS | "
                f"Sample Rate: {sample_rate} Hz | "
                f"Duration: {len(audio) / sample_rate:.2f}s"
            )

        except Exception as error:
            print(f"{filename}: FAIL | {error}")

    else:
        print(f"{filename}: FILE NOT FOUND")

print("-------------------------")
print("Final Testing Completed!")