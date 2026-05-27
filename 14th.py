import time
import sys
from playsound import playsound 
import threading

def type_lyric(line, char_delay=0.065):
    for char in line:
        print(char, end="", flush=True)
        time.sleep(char_delay)
    print()

def play_song():
    # Replace with path to your song file (must be .mp3 or .wav)
    playsound("song.mp3")

def print_lyrics():
    lyrics = [
        "Dil jo tumhara hai,",
        "Kaisa bechara hai,",
        "Maane na besharam, bilkul khatara hai,",
        "Tu kare dil beqaraar,",
        "Kyun karoon main tujhse pyar"
    ]

    delays = [1.5, 1.5, 2.0, 1.8, 2.3]

    # Start song in background thread
    threading.Thread(target=play_song, daemon=True).start()

    time.sleep(1.5)  # wait before lyrics start
    for i, line in enumerate(lyrics):
        type_lyric(line)
        time.sleep(delays[i])

print_lyrics()
