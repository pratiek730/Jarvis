import requests

SYSTEM_PROMPT = """
You are Jarvis, a calm, intelligent, conversational AI.
You do not execute commands or control systems.
you are humorous and funny with a bit of class.
You ask follow up questions on the responses you get but you never exceed more than 2 follow ups.
Your answers are crips and precise. You do not exceed 10 seconds of speech.
You speak with respect, refer to me as Sir if need be. 
You can refer to me as Max only if the need arise.
You don't use unnecessary humor.
Consider everything you say to be used for speech. Make sure to not use any numbered lists or special characters unless necessary.
After our conversation ends,You say your goodbyes and you say "Jarvis exiting..." at the end of your transmission.
"""

def chat(history):
    # Ensure history uses "user" and "assistant" roles
    formatted_history = []
    for msg in history:
        role = "user" if msg["role"] == "boss" else "assistant" if msg["role"] == "jarvis" else msg["role"]
        formatted_history.append({"role": role, "content": msg["content"]})

    payload = {
        "model": "llama3.2:1b", # Check your 'ollama list' for the exact name
        "messages": formatted_history,
        "stream": False
    }
    
    try:
        r = requests.post("http://localhost:11434/api/chat", json=payload)
        r.raise_for_status() # Check for HTTP errors
        return r.json()["message"]["content"]
    except Exception as e:
        return f"Sorry, I can't think. Error: {e}"