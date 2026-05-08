import json
import queue
import sounddevice as sd

from vosk import Model, KaldiRecognizer

SAMPLE_RATE = 16000
WAKE_PHRASES = ["jarvis", "hey jarvis", "ok jarvis", "hello jarvis", "hi jarvis", "jarvis wake up", "wake up jarvis", "jarvis are you there", "are you there jarvis"]


MODEL_PATH = "./vosk-model-small-en-us-0.15/vosk-model-small-en-us-0.15"

model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, SAMPLE_RATE, json.dumps(WAKE_PHRASES))

audio_queue = queue.Queue()


def audio_callback(indata, frames, time, status):
    if status:
        print(status)
    audio_queue.put(bytes(indata))

def detect():
    print("jarvis on standby...")
    with sd.RawInputStream(
        samplerate=SAMPLE_RATE,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=audio_callback
    ):
        while True:
            data = audio_queue.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "").lower()

                if text in WAKE_PHRASES:
                    return text

    