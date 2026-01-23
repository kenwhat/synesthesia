import time
from threading import Thread, Lock

lock = Lock()

def animate_text(text, char_delay):
    """Animate text character by character"""
    with lock:
        for char in text:
            print(char, end='', flush=True)
            time.sleep(char_delay / 1000.0)
        print()

def display_lyric(lyric, char_delay):
    """Display lyric with support for manual line breaks (|)"""
    
    if '|' in lyric:
        # Manual splits with |
        print("\n" + "="*40)
        start_pos = 0
        line_num = 0
        
        segments = lyric.split('|')
        
        for segment in segments:
            segment = segment.strip()
            
            # Empty segment means screen transition (||)
            if segment == '' and line_num > 0:
                print("-" * 40)
                line_num = 0
                continue
            
            if segment == '':
                continue
            
            # Display segment
            print(f"Line {line_num + 1}: ", end='')
            animate_text(segment, char_delay)
            line_num += 1
    
    elif len(lyric) <= 40:
        # Fits on one line
        print("\n" + "="*40)
        print("Line 1: ", end='')
        animate_text(lyric, char_delay)
    
    else:
        # Auto-split into two lines at last space
        print("\n" + "="*40)
        split_pos = 40
        
        for i in range(39, -1, -1):
            if i < len(lyric) and lyric[i] == ' ':
                split_pos = i
                break
        
        line1 = lyric[:split_pos]
        line2 = lyric[split_pos:].strip()
        
        print("Line 1: ", end='')
        animate_text(line1, char_delay)
        
        print("Line 2: ", end='')
        animate_text(line2, char_delay)

def sing_song():
    """Main song display function"""
    lyrics = [
        (22000, "Save your smile", 200),
        (28000, "Everything fades|through time", 100),
        (33000, "I'm lost for words", 200),
        (39000, "Endlessly waiting for you", 100),
        (44000, "Stay with me", 200),
        (50000, "Yes, I know, this can't be", 100),
        (55000, "As morning comes", 200),
        (61000, "I'll say goodbye|to you when I'm||done", 100),
        (66000, "Through the sun", 200),
        (71000, "Because I'm|waiting for you||waiting for this", 170),
        (79000, "Dream to come|true, just to||be with you", 100),
        (85000, "And if I die|remember these||lines", 102),
        (90000, "I'm always here|guarding your||lifeeeeeeeeeeee", 150),
        (98000, "guarding your|lifeeeeee", 200)
    ]
    
    start_time = time.time() * 1000
    current_lyric = 0
    
    print("Song starting...\n")
    
    while current_lyric < len(lyrics):
        current_time = time.time() * 1000 - start_time
        
        if current_time >= lyrics[current_lyric][0]:
            start_ms, text, char_delay = lyrics[current_lyric]
            display_lyric(text, char_delay)
            current_lyric += 1
        
        time.sleep(0.01)
    
    print("\n" + "="*40)
    print("Song Complete! Thank you...")
    print("="*40)

if __name__ == "__main__":
    try:
        sing_song()
    except KeyboardInterrupt:
        print("\nSong interrupted")