"""
Step 2: Jarvis that can listen AND speak, and understand a few basic commands.

Commands it understands right now:
- "hello" / "hi jarvis"       -> greets you back
- "time"                      -> tells you the current time
- "open notepad"              -> opens Notepad
- "search ..."                -> asks what to search, then opens it in Google
- "exit" / "stop" / "goodbye" -> shuts Jarvis down

Run it with:
    python step2_jarvis_basic.py

Then just talk after you see "Listening..." printed in the terminal.
"""

import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import os

# ---------------- SETUP ----------------

# Text-to-speech engine (Jarvis's "mouth")
engine = pyttsx3.init()
engine.setProperty('rate', 170)

# Speech-to-text recognizer (Jarvis's "ears")
recognizer = sr.Recognizer()


def speak(text):
    """Make Jarvis say something out loud, and print it so you can read along."""
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()


def listen():
    """
    Turn on the microphone, listen for one phrase, and return what it
    understood as lowercase text. Returns "" if nothing was understood.
    """
    with sr.Microphone() as source:
        print("Listening...")
        # Spend half a second measuring background noise, so Jarvis can
        # tell the difference between silence and you talking.
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        # Sends the audio to Google's speech recognition service (needs
        # an internet connection) and gets text back.
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text.lower()
    except sr.UnknownValueError:
        # Heard sound, but couldn't turn it into words.
        return ""
    except sr.RequestError:
        speak("I can't reach the speech service. Check your internet connection.")
        return ""


def respond_to(command):
    """
    Look at the text Jarvis heard and decide what to do.
    Returns False when Jarvis should shut down, True to keep going.
    """
    if command == "":
        return True  # didn't catch anything -- just listen again

    if "hello" in command or "hi jarvis" in command:
        speak("Hello! How can I help you?")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")

    elif "open notepad" in command:
        speak("Opening Notepad.")
        os.system("notepad")

    elif "search" in command:
        speak("What should I search for?")
        query = listen()
        if query:
            webbrowser.open(f"https://www.google.com/search?q={query}")
            speak(f"Here's what I found for {query}")

    elif "exit" in command or "stop" in command or "goodbye" in command:
        speak("Goodbye! Shutting down.")
        return False

    else:
        speak("I heard you, but I don't know that command yet.")

    return True


# ---------------- MAIN LOOP ----------------

speak("Jarvis is online.")

running = True
while running:
    heard = listen()
    running = respond_to(heard)
