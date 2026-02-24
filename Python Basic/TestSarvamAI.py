import speech_recognition as sr
from sarvamai import SarvamAI


client = SarvamAI(api_subscription_key="YOUR_NEW_KEY")

recog = sr.Recognizer()

while True:
    with sr.Microphone() as source:
        print("Speak something (say exit to stop)...")
        recog.adjust_for_ambient_noise(source, duration=1)
        audio = recog.listen(source)

    try:
        text = recog.recognize_google(audio)
        print("You said:", text)

        if text.lower() == "exit":
            print("Exiting...")
            break


        ai_reply =client.text.translate(
                    input="text",
                    source_language_code="auto",
                    target_language_code="bn-IN",
                )
        print("AI:", ai_reply)

    except sr.UnknownValueError:
        print("Could not understand audio")

    except sr.RequestError:
        print("Network error")

    except Exception as e:
        print("Error:", e)