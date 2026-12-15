import soundfile as sf
import numpy as np

# Load recorded audio
audio_data, sample_rate = sf.read("recording.wav")

# Each chunk will contain 1 second of audio
chunk_duration = 1

# Calculate samples per chunk
samples_per_chunk = sample_rate * chunk_duration

# Split audio into chunks
chunks = [
    audio_data[i:i + samples_per_chunk]
    for i in range(0, len(audio_data), samples_per_chunk)
]

print("Total Audio Chunks:", len(chunks))

# Save each chunk separately
for index, chunk in enumerate(chunks, start=1):
    filename = f"chunk_{index}.wav"

    sf.write(filename, chunk, sample_rate)

    print(f"{filename} saved successfully!")

print("Audio Chunking Completed!")