import soundfile as sf
from scipy.signal import resample_poly

# Load original audio
audio_data, original_rate = sf.read("recording.wav")

# Convert sample rate from 16000 Hz to 8000 Hz
resampled_audio = resample_poly(
    audio_data,
    up=1,
    down=2
)

# Save converted audio
new_sample_rate = 8000

sf.write(
    "recording_8000hz.wav",
    resampled_audio,
    new_sample_rate
)

# Verify converted audio
verified_audio, verified_rate = sf.read("recording_8000hz.wav")

print("Original Sample Rate:", original_rate)
print("New Sample Rate:", verified_rate)
print("Original Audio Samples:", len(audio_data))
print("New Audio Samples:", len(verified_audio))
print("Original Duration:", len(audio_data) / original_rate)
print("Converted Duration:", len(verified_audio) / verified_rate)

print("Sample Rate Conversion Completed!")