"""
Step 1: Give Jarvis a voice (Text-to-Speech test)

What this script does:
- Starts up a text-to-speech "engine"
- Makes it say one sentence out loud through your speakers

Run it with:
    python step1_speak_test.py
"""

import pyttsx3

# Start the text-to-speech engine and store it in a variable so we can
# reuse it, instead of creating a brand new one every time.
engine = pyttsx3.init()

# Set how fast it talks. Default is around 200 words per minute.
engine.setProperty('rate', 170)

# Queue up the sentence we want spoken.
# NOTE: this does NOT play any sound yet -- it just adds it to a to-do list.
engine.say("Hello, I am Jarvis. I am now online.")

# This is the line that actually plays the audio, and pauses the program
# until the speaking is finished.
engine.runAndWait()

print("If you heard that out loud, text-to-speech is working correctly!")
