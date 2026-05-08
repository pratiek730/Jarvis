import sounddevice as sd
import numpy as np

def listen(seconds=5, rate=16000):
    audio = sd.rec(
        int(seconds * rate),
        samplerate=rate,
        channels=1,
        dtype="float32"
    )
    sd.wait()
    return audio.flatten()

def listen_dynamic(rate=16000, silence_limit=2.0, threshold=0.01):
    """
    Listens until silence is detected and returns the flattened audio array.
    
    :param rate: Sampling rate
    :param silence_limit: Seconds of silence before stopping
    :param threshold: Volume level to consider as 'silence' (0.01 is a good start)
    """
    print("Listening...")
    
    audio_data = []
    silent_chunks = 0
    speaking_started = False
    
    # Define the block size (0.1 seconds per chunk)
    block_size = int(rate * 0.1)

    with sd.InputStream(samplerate=rate, channels=1, dtype='float32') as stream:
        while True:
            # Read a small chunk of audio
            chunk, overflowed = stream.read(block_size)
            audio_data.append(chunk)
            
            # Calculate volume (RMS)
            volume = np.sqrt(np.mean(chunk**2))
            
            if volume > threshold:
                speaking_started = True
                silent_chunks = 0
            else:
                if speaking_started:
                    silent_chunks += 1
            
            # If silence lasts longer than silence_limit, stop
            if speaking_started and (silent_chunks > (silence_limit / 0.1)):
                print("Processing...")
                break
                
    # Concatenate all chunks and flatten
    return np.concatenate(audio_data).flatten()