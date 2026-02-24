import pyttsx3
from gtts import gTTS
import os

engine = pyttsx3.init()

def speak(text, language="en"):
    
    if language == "hi":
        # Use gTTS
        tts = gTTS(text=text, lang="hi", slow=True,tld="co.in")
        tts.save("temp.mp3")
        os.system("start temp.mp3")
        
    else:
        # Use pyttsx3
        engine.say(text)
        engine.runAndWait()


# Test
speak("Hello Sanket, you are learning AI.", "en")
speak("नमस्ते संकेट, आप AI डेवलपर बन रहे हैं।", "hi")