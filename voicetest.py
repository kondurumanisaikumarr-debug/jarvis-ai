import openwakeword
from openwakeword.model import Model
import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel
import pyttsx3

print("Jarvis AI Agent - Always Listening")
print("Say 'Hey Jarvis' to activate")

# 1. Load model
owwModel = Model(wakeword_models=["hey_jarvis_v0.1"])
print("Model loaded successfully!")

# 2. Config
samplerate = 16000
chunk_size = 1280

# Load whisper model once (IMPORTANT for performance)
whisper_model = WhisperModel("tiny", device="cpu", compute_type="int8")


def audio_callback(indata, frames, time, status):
    if status:
        print(f"Mic Status: {status}")

    try:
        # Convert audio
        audio_data = indata.copy().ravel().astype(np.float32)

        max_val = np.max(np.abs(audio_data))
        if max_val > 0:
            audio_data = audio_data / max_val

        # Predict wake word
        predictions = owwModel.predict(audio_data)

        for model_name, score in predictions.items():
            if score > 0.1:
                print(f"{model_name} Score: {score:.3f}")

            if score > 0.3:
                print("\nWAKE WORD DETECTED! Welcome back.")
                print("Listening for your command...")

                owwModel.reset()

                # Record command
                command = sd.rec(
                    int(3 * samplerate),
                    samplerate=samplerate,
                    channels=1,
                    dtype='int16'
                )
                sd.wait()

                audio_float = command.flatten().astype(np.float32) / 32768.0

                # Speech to text
                segments, info = whisper_model.transcribe(audio_float, beam_size=1)
                text = "".join([segment.text for segment in segments]).strip()

                print(f"You said: {text}")

                # Text to speech
                if text:
                    print("Jarvis responding...")
                    engine = pyttsx3.init()
                    engine.setProperty('rate', 150)
                    engine.say(f"You said: {text}")
                    engine.runAndWait()

                print("\nListening for 'Hey Jarvis'...")

    except Exception as e:
        print(f"Error in callback: {e}")


# 3. Start stream
print("\nStarting audio stream...")

try:
    with sd.InputStream(
        samplerate=samplerate,
        channels=1,
        blocksize=chunk_size,
        dtype='float32',
        callback=audio_callback
    ):
        print("READY! Speak 'Hey Jarvis'")
        while True:
            sd.sleep(1000)

except KeyboardInterrupt:
    print("\nJarvis shutting down safely...")
except Exception as e:
    print(f"\nError: {e}")
