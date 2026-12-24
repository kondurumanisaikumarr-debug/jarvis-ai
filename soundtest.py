import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write

samplerate = 16000
duration = 5

print("Recording...")
recording = sd.rec(int(duration * samplerate),
                   samplerate=samplerate,
                   channels=1,
                   dtype="int16")
sd.wait()

print("Max value:", np.max(recording))

write("test.wav", samplerate, recording)
print("Saved as test.wav")