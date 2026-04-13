import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import sounddevice as sd
from scipy.io.wavfile import write

engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def record_audio():
    fs = 44100
    seconds = 5
    speak("Listening")

    recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()

    write("input.wav", fs, recording)

    return "input.wav"

def listen():

    r = sr.Recognizer()

    audio_file = record_audio()

    with sr.AudioFile(audio_file) as source:
        audio = r.record(source)

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except:
        speak("Sorry I did not understand")
        return ""

speak("Hello, I am your voice assistant")

while True:

    command = listen()

    if "hello" in command:
        speak("Hello, how can I help you")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak("The time is " + time)

    elif "date" in command:
        date = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + date)

    elif "who is" in command:

        person = command.replace("who is", "")
        person = person.replace("my", "")
        person = person.replace("the", "")
        person = person.strip()

        try:
            info = wikipedia.summary(person, 2)
            speak(info)

        except:
            speak("Sorry, I could not find information about " + person)

    elif "exit" in command or "stop" in command:
        speak("Goodbye")
        break