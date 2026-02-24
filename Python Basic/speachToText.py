import speech_recognition as sr
import pyttsx3
import os
from gtts import gTTS
recognizer = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
with sr.Microphone() as source:
    print("speak something...")
    audio = recognizer.listen(source)
try:
    text = recognizer.recognize_google(audio)
    print("you said: " + text)
    # engine.say(text)
    # engine.runAndWait()
    tts = gTTS(text=text, slow=True,tld="co.in")
    tts.save("temp.mp3")
    os.system("start temp.mp3")
except sr.RequestError:
    print("Network error")
except Exception as e:
    print("Sorry could not recognize your voice")