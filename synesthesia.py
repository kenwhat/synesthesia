import time
from threading import Thread, Lock
import sys
from unicodedata import name

lock = Lock()

def animate_text(text, delay=0.1):
    with lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

def sing_lyric(lyric, delay, speed):
    time.sleep(delay)
    animate_text(lyric, speed)

def sing_song():
    lyrics = [
        ("Save your smile", 0.2),
        ("Everything fades through time", 0.1),
        ("I'm lost for words", 0.2),
        ("Endlessly waiting for you", 0.1),
        ("Stay with me", 0.2),  
        ("Yes, I know, this can't be", 0.1),
        ("As morning comes", 0.2),
        ("I'll say goodbye to you when I'm done", 0.1),
        ("Through the sun", 0.2),   

        ("Because I'm waiting for you, waiting for this", 0.1),
        ("Dream to come true, just to be with you", 0.1),
        ("And if I die, remember these lines", 0.1),
        ("I'm always here guarding your life", 0.1),
        ("guarding your life", 0.2),
    ]
    delays = [22.0, 28.0, 33.0, 39.0, 44.0, 50.0, 55.0, 61.0, 66.0, 71.0, 79.0,
              85.0, 90.0, 98.0]
#6, 5, 6, 5, 6, 5, 6, 4, 5, 6, 8, 6, 5, 5

    threads = [] 
    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]
        t = Thread(target=sing_lyric, args=(lyric, delays[i], speed))
        threads.append(t)
        t.start()
    
    for thread in threads:
        thread.join()

if __name__ == "__main__":
    sing_song()