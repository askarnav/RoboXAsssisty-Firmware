import pyttsx3 as speaker
import speech_recognition as speech
from automation import Chatbot

recognizer = speech.Recognizer()
mic = speech.Microphone()
bot = Chatbot()


def speak(text):
    engine = speaker.init()
    engine.setProperty('rate', 165)
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def give_answer(user_query):
    bot.process_command(user_query)
    answer = bot.get_live_answer()
    print(f"Bot: {answer}")
    speak(answer)



with mic as source:
    print("Calibrating background noise... Please wait.")
    recognizer.adjust_for_ambient_noise(source, duration=1)
    speak("I am ready. How can I help?")

    while True:
        try:
            print("Listening...")
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=6)
            command = recognizer.recognize_google(audio)
            print(f"You: {command}")

            if 'stop' in command.lower() or 'quit' in command.lower():
                speak("Goodbye!")
                break

            give_answer(command)

        except speech.WaitTimeoutError:
            continue
        except speech.UnknownValueError:
            continue
        except speech.RequestError:
            speak("Could not connect to the speech recognition service.")
        except Exception as e:
            print(f"Unexpected error: {e}")
            speak("Some error occurred during execution.")