import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

engine = pyttsx3.init()


def speak(text):
    engine.say(text)
    engine.runAndWait()


def take_command():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio)
        command = command.lower()
        print("You said:", command)
        return command

    except Exception:
        print("Sorry, I did not understand.")
        return ""


def run_assistant():
    speak("Hello, I am your AI voice assistant. How can I help you?")

    while True:
        command = take_command()

        if "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {current_time}")

        elif "date" in command:
            today = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {today}")

        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "exit" in command or "stop" in command:
            speak("Goodbye")
            break

        elif command != "":
            speak("Please try another command")


if __name__ == "__main__":
    run_assistant()
