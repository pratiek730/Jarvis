import sounddevice as sd
import queue
import sys
import json
import numpy as np
from vosk import Model, KaldiRecognizer

# --- Configuration ---
MODEL_PATH = "model"  # Path to your unzipped Vosk model folder
SAMPLERATE = 16000
SILENCE_THRESHOLD = 5  # Adjust this based on mic sensitivity (Energy level)
SILENCE_DURATION = 2.0  # Seconds of silence to trigger "stop"

# --- State Variables ---
q = queue.Queue()
model = Model(r"D:\Jarvis\vosk-model-small-en-us-0.15\vosk-model-small-en-us-0.15")
recognizer = KaldiRecognizer(model, SAMPLERATE)

def callback(indata, frames, time, status):
    """This is called by sounddevice for every chunk of audio."""
    if status:
        print(status, file=sys.stderr)
    q.put(bytes(indata))

def listen_dynamic():
    print("\nListening... (Speak now)")
    
    # Start the microphone stream
    with sd.RawInputStream(samplerate=SAMPLERATE, blocksize=8000, dtype='int16',
                           channels=1, callback=callback):
        
        full_text = ""
        silence_counter = 0
        speaking_started = False
        
        while True:
            data = q.get()
            
            # 1. Detect Silence (Calculate Volume)
            # Convert raw bytes to numpy array to calculate amplitude
            audio_array = np.frombuffer(data, dtype=np.int16)
            volume = np.linalg.norm(audio_array) * 10 / np.sqrt(len(audio_array)) # Simple RMS
            
            if volume < SILENCE_THRESHOLD:
                if speaking_started:
                    silence_counter += 0.5 # Approx time per loop (depends on blocksize)
            else:
                speaking_started = True
                silence_counter = 0
                
            # 2. Stop if Silent for too long
            if speaking_started and silence_counter > SILENCE_DURATION:
                print("Silence detected. Processing...")
                break
                
            # 3. Stream to Vosk for Recognition
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                if result['text']:
                    print(f"Partial: {result['text']}")
                    full_text += " " + result['text']

        # Get any remaining text in the buffer
        final = json.loads(recognizer.FinalResult())
        full_text += " " + final['text']
        
        return full_text.strip()

# Test it independently
if __name__ == "__main__":
    print(f"You said: {listen_dynamic()}")