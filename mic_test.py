import sounddevice as sd
import numpy as np
import sys
from pathlib import Path

# Use the same settings as your Jarvis script
FS = 16000
DURATION = 3

def print_devices():
	devices = sd.query_devices()
	print('Available input devices (index, name):')
	for i, d in enumerate(devices):
		if d.get('max_input_channels', 0) > 0:
			print(i, d['name'])


def main():
	# Optional CLI args: record_device play_device
	rec_dev = int(sys.argv[1]) if len(sys.argv) > 1 else None
	play_dev = int(sys.argv[2]) if len(sys.argv) > 2 else None

	print('--- Testing Mic ---')
	print_devices()
	if rec_dev is not None:
		print(f'Using record device: {rec_dev}')
	if play_dev is not None:
		print(f'Using playback device: {play_dev}')

	print('Speak now!')

	# Record audio into a NumPy array
	recording = sd.rec(int(DURATION * FS), samplerate=FS, channels=1, dtype='int16', device=rec_dev)
	sd.wait()  # Wait until recording is finished

	# Print some stats to help debug silent recordings
	arr = np.asarray(recording)
	print('recording shape:', arr.shape, 'dtype:', arr.dtype)
	print('min, max, mean:', arr.min(), arr.max(), float(arr.mean()))
	if np.all(arr == 0):
		print('Recorded all zeros — likely wrong device, permission denied, or mute.')

	# Save to file for manual inspection
	try:
		import soundfile as sf
		sf.write('mic_test.wav', arr, FS, subtype='PCM_16')
		print('Saved mic_test.wav')
	except Exception:
		try:
			from scipy.io import wavfile
			wavfile.write('mic_test.wav', FS, arr)
			print('Saved mic_test.wav (scipy)')
		except Exception:
			print('Could not save mic_test.wav (soundfile/scipy not available)')

	print('Playing back...')
	sd.play(recording, FS, device=play_dev)
	sd.wait()  # Wait until playback is finished

	print("Done. If the playback was silent or noisy, check your 'Camo' mic settings and Windows Microphone privacy.")


if __name__ == '__main__':
	main()