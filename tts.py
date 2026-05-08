import subprocess

def speak(text):
    # piper uses s16le (16-bit signed integer) 
    # 'high' models are 22050Hz, mono
    # Remove new lines and carriage returns to prevent shell command breakage
    clean_text = text.replace('\n', ' ').replace('\r', ' ')
    # We use 'cmd /c' to let Windows handle the pipe natively
    # Using -ch_layout mono (modern ffplay) or -channels 1 (older)
    command = (
        f'echo {clean_text} | '
        f'piper --model voices/Jarvis/jarvis-high.onnx --output_raw | '
        f'ffplay -nodisp -autoexit -f s16le -ar 22050 -ch_layout mono -i pipe:0'
    )
    
    # stderr=subprocess.DEVNULL keeps your console clean
    subprocess.run(command, shell=True, stderr=subprocess.DEVNULL)

# speak("Hello I am here. Ready to work?")