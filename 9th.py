import pyttsx3

# Initialize the engine
engine = pyttsx3.init()

# Set speaking rate
rate = engine.getProperty('rate')
print("Current speaking rate:", rate)
engine.setProperty('rate', 125)

# Set volume
volume = engine.getProperty('volume')
print("Current volume level:", volume)
engine.setProperty('volume', 1.0)

# Set voice (male/female depending on system)
voices = engine.getProperty('voices')
if len(voices) > 1:
    engine.setProperty('voice', voices[1].id)  # Usually female
else:
    engine.setProperty('voice', voices[0].id)  # Default

# Speak text
engine.say("Hello, World!")
engine.say("My current speaking rate is " + str(rate))
engine.runAndWait()

# Save audio to a file
engine.save_to_file("Hello, World!", "output.mp3")
engine.runAndWait()
