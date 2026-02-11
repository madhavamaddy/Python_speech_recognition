import speech_recognition as sr

def voice_to_text(language="en-IN"):
    """
    Converts speech from the microphone to text.
    :param language: Language code (default: English - India)
    """
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Adjusting for background noise... Please wait.")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("🎤 Speak now...")

            audio_data = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            print("Processing your speech...")

           
            text = recognizer.recognize_google(audio_data, language=language)
            print(f"You said: {text}")

    except sr.WaitTimeoutError:
        print("Listening timed out. Please speak within the time limit.")
    except sr.UnknownValueError:
        print("Could not understand the audio. Please try again.")
    except sr.RequestError as e:
        print(f"⚠️ Could not request results; check your internet connection. Error: {e}")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    voice_to_text()
