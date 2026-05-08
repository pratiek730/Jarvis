from faster_whisper import WhisperModel

model = WhisperModel(
    "medium",
    device="cpu",
    compute_type="int8"
)

def transcribe(audio):
    segments, _ = model.transcribe(audio)
    return " ".join(s.text for s in segments)