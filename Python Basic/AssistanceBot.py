import os
import sys
import speech_recognition as sr
from openai import OpenAI



# Configuration


API_KEY = os.getenv("OPENAI_API_KEY")

if not API_KEY:
    print("ERROR: OPENAI_API_KEY not found in environment variables.")
    sys.exit(1)

client = OpenAI(api_key=API_KEY)
recognizer = sr.Recognizer()



# Functions

#convert speech to text
def listen_to_user():
    """Capture voice input and convert to text"""
    try:
        with sr.Microphone() as source:
            print("Speak...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=5)

        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text

    except sr.WaitTimeoutError:
        print("Listening timeout. Please try again.")
    except sr.UnknownValueError:
        print("Could not understand audio.")
    except sr.RequestError:
        print("Network error with speech recognition.")
    except Exception as e:
        print(f"Unexpected error (Speech): {e}")

    return None

# Get AI response from OpenAI
def get_ai_response(prompt):
    """Send user input to OpenAI and return response"""
    try:
        response = client.responses.create(
            model="gpt-5.2",
            input=prompt,
        )

        return response.output_text

    except Exception as e:
        print(f"OpenAI API Error: {e}")
        return None



# Main Execution
def main():
    print("AI Assistant Ready\n")

    user_text = listen_to_user()
    print(f"User Input: {user_text}")
    if not user_text:
        return

    ai_reply = get_ai_response(user_text)

    if ai_reply:
        print("AI:", ai_reply)
    else:
        print("Failed to generate AI response.")


if __name__ == "__main__":
    main()