import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import webbrowser

# Through This Jarvis Can Speak
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# From This Code It Take And aslo Exiecute it
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        print("Recognizing...")
        command = r.recognize_google(audio, language='en-IN')
        print("You said:", command)
        return command.lower()
    except:
        print("Could not understand")
        return ""


speak("Hello, I am Jarvis. How can I help you?")

while True:
    command = take_command()

    if command == "":
        continue

    # This is for give Time
    if "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {time}")

    # This Code is For Give a Date
    elif "date" in command:
        date = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {date}")

    # Through This It can Open Youtube
    elif "open youtube" in command or "open yt" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    # By This Jarvis Open Google
    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")


    # Open Wikipedia 
    elif "wikipedia" in command:
        speak("Searching Wikipedia")
        query = command.replace("wikipedia", "")
        try:
            result = wikipedia.summary(query, sentences=2)
            speak(result)
        except:
            speak("Sorry, I could not find that")

    # This is For Exit Throw It
    elif "exit" in command or "quit" in command or "stop" in command:
        speak("Goodbye")
        break

    else:
        speak("Sorry, I did not understand that")
