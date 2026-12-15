
import sounddevice as sd
import soundfile as sf
import matplotlib.pyplot as plt
import numpy as np

# 1. Audio Settings
duration = 5
sample_rate = 16000

# 2. Record Audio
print("Recording started... Speak now!")

audio = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1
)

sd.wait()

# 3. Save Audio
sf.write("recording.wav", audio, sample_rate)

print("Recording saved successfully!")

# 4. Verify Saved Audio
audio_data, sample_rate = sf.read("recording.wav")

print("\nAudio Verification:")
print("Duration:", len(audio_data) / sample_rate, "seconds")
print("Sample Rate:", sample_rate, "Hz")
print("Audio Shape:", audio_data.shape)
print("Audio File Verified Successfully!")

# 5. Generate Waveform
time = np.arange(len(audio_data)) / sample_rate

plt.figure(figsize=(12, 4))
plt.plot(time, audio_data)

plt.title("Voice Recording Waveform")
plt.xlabel("Time (Seconds)")
plt.ylabel("Amplitude")
plt.grid()

plt.show()

# 6. Silence Detection
threshold = 0.01

loud_samples = np.abs(audio_data) > threshold

speaking_samples = np.sum(loud_samples)
silent_samples = len(audio_data) - speaking_samples

speaking_duration = speaking_samples / sample_rate
silence_duration = silent_samples / sample_rate

print("\nSilence Detection Results:")
print("Speaking duration:", round(speaking_duration, 2), "seconds")
print("Silence duration:", round(silence_duration, 2), "seconds")

print("\nAudio Processing Completed!")
