import os
import tempfile
import uuid

import pygame
from gtts import gTTS


def speak(text):
    """Convert text to speech and play it. Needs internet."""
    print(f"Jarvis: {text}")

    # Save the audio in the Windows temp folder
    filename = os.path.join(tempfile.gettempdir(), f"jarvis_voice_{uuid.uuid4().hex}.mp3")
    try:
        gTTS(text=text, lang="hi", slow=False).save(filename)
        pygame.mixer.init()
        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.wait(100)
    except Exception as e:
        print(f"[SPEAKER ERROR]: {e}")
    finally:
        # Close the mixer first, so the file can be deleted
        pygame.mixer.quit()
        if os.path.exists(filename):
            os.remove(filename)