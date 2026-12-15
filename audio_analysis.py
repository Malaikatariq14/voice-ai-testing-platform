import soundfile as sf
import numpy as np

# Load recorded audio
audio_data, sample_rate = sf.read("recording.wav")

# Peak Amplitude
peak_amplitude = np.max(np.abs(audio_data))

# RMS Volume
rms_volume = np.sqrt(np.mean(audio_data ** 2))

print("Audio Quality Analysis")
print("----------------------")

print("Peak Amplitude:", round(peak_amplitude, 4))
print("RMS Volume:", round(rms_volume, 4))

print("Audio Analysis Completed!")