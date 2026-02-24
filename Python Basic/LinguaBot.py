import speech_recognition as sr
import pygame
from gtts import gTTS
import pyttsx3
import os
import time

pygame.mixer.init()
engine = pyttsx3.init()
recognizer = sr.Recognizer()
def speak(text,lang="en",accent="co.in"):
    tts = gTTS(text=text,lang=lang ,tld=accent,slow=True)
    tts.save("temp.mp3")
    
    pygame.mixer.music.load("temp.mp3")
    pygame.mixer.music.play()
    
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    pygame.mixer.music.stop()
    pygame.mixer.music.unload()
    time.sleep(0.2)
    
    os.remove("temp.mp3")


while True:
    with sr.Microphone() as source:
        print("start Speeaking and say exit to stop the program")
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print("you said: "+ text)
        if text.lower() == "exit":
            print("Exiting the program...")
            break
        speak(text,"hi","co.in")
    except sr.UnknownValueError:
        print("Sorry could not recognize your voice")
    except sr.RequestError:
        print("Network error")
    except Exception as e:
        print("⚠ Error:", e)

pygame.mixer.quit()