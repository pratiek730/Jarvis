from audio import listen, listen_dynamic
from wake_word import detect
from stt import transcribe
from llm import chat,SYSTEM_PROMPT
from tts import speak
# from audio_dynamic import listen_dynamically


while True:
    conversation = [
        {"role" : "system",
        "content" : SYSTEM_PROMPT}
    ]


    # print("Friday is sleeping...")

    text = detect()
    print("Awake Sir")
    conversation.append({"role": "user", "content": text})
    greeting = chat(conversation)
    print("Jarvis: ", greeting)
    speak(greeting)
    conversation.append({"role": "assistant", "content": greeting})
    while True:
        
        print("listening...")
        # user_audio = listen(6)
        user_audio = listen_dynamic()
        print("thinking...")
        text = transcribe(user_audio)
        
        if not text.strip():
            continue
        print("You: ", text)
        conversation.append({"role": "user", "content": text})
        
        response = chat(conversation)
        conversation.append({"role": "assistant", "content": response})
        
        print("Jarvis: ", response)
        speak(response)
        if response.strip().endswith("Jarvis exiting..."):
            break
            