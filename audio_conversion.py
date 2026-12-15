import soundfile as sf

# Load original WAV audio
audio_data, sample_rate = sf.read("recording.wav")

# Save audio in FLAC format
sf.write(
    "recording.flac",
    audio_data,
    sample_rate,
    format="FLAC"
)

print("Original format: WAV")
print("Converted format: FLAC")
print("Sample Rate:", sample_rate)
print("Audio Conversion Completed!")