import sounddevice as sd

try:
    # Get default input device
    device = sd.query_devices(kind="input")

    print("Microphone Found Successfully!")
    print("Device Name:", device["name"])
    print("Maximum Input Channels:", device["max_input_channels"])
    print("Default Sample Rate:", device["default_samplerate"])

    if device["max_input_channels"] > 0:
        print("Microphone is ready for recording!")
    else:
        print("No input channels available!")

except Exception as error:
    print("Microphone validation failed!")
    print("Error:", error)