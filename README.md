# Jarvis AI — Voice Assistant Prototype

A local Python voice-assistant prototype featuring wake-word detection (`"Hey Jarvis"`), offline speech-to-text transcription, and text-to-speech responses.

Built by **Konduru Mani Sai Kumar Reddy** · [Portfolio](https://mani-sai-kumar-reddy.vercel.app/)

## Features
- **Wake-word detection** using `openwakeword` (`hey_jarvis_v0.1`)
- **Offline speech-to-text** using `faster-whisper` (`tiny`, CPU `int8`)
- **Spoken responses** using `pyttsx3`
- **Microphone recording check** script (`soundtest.py`)

## Project Files
- `voicetest.py` — Always-listening voice assistant loop (`"Hey Jarvis"` → 3-second command capture → Whisper transcription → spoken reply)
- `soundtest.py` — Records 5 seconds of 16 kHz mono audio and saves it to `test.wav` to verify your microphone works
- `requirements.txt` — Python dependencies

## Setup & Run
```bash
pip install -r requirements.txt
```

1. Test your microphone (optional):
   ```bash
   python soundtest.py
   ```
2. Start Jarvis AI:
   ```bash
   python voicetest.py
   ```
3. Say **"Hey Jarvis"**, wait for the detection message, then speak your command. Press `Ctrl+C` to stop.

> Note: On first run, `openwakeword` and `faster-whisper` download their small pre-trained models automatically.
