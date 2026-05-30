import speech_recognition as sr
import webbrowser
import pyttsx3

recognizer = sr.Recognizer()

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def processCommand(c):

    c = c.lower()

    if "open google" in c:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in c:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    else:
        speak("Sorry, I don't understand the command")

if __name__ == "__main__":

    speak("Initializing Leo...")

    while True:

        r = sr.Recognizer()

        try:
            with sr.Microphone() as source:

                print("Listening...")
                audio = r.listen(
                    source,
                    timeout=2,
                    phrase_time_limit=3
                )

            word = r.recognize_google(audio)

            print("You said:", word)

            if "hello" in word.lower():

                print("Wake word detected")

                speak("Yeah, Leo here")

                with sr.Microphone() as source:

                    print("Leo Active...")
                    audio = r.listen(source)

                    command = r.recognize_google(audio)

                    print("Command:", command)

                    processCommand(command)

        except Exception as e:
            print("Error:", e)