# Playing audio in python

import time
import mixer
import random

def play_sound1():
    audio_file = random.randrange(1,4)
    mixer.init()
    mixer.music.load(str(audio_file)+".mp3")
    mixer.music.play()
    while mixer.music.get_busy():
        time.sleep(1)


play_sound1()