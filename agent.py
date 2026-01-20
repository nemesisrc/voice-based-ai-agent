import speech_recognition as sr
import pyttsx3
import openai
import os
from dotenv import load_dotenv
load_dotenv()


openai.api_key = os.getenv("OPENAI_API_KEY")


def talk(text):
    pass

def get_audio():
    pass

def chat_with_gpt(message):
    pass

while True:
    try:
        user_input = get_audio()
        reply = chat_with_gpt(user_input)
        print("chatmini",reply)
        talk(reply)
    except Exception as e:
        talk("sorry i didnt get that")

