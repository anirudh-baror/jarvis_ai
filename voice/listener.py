import speech_recognition as sr

# None = default mic. Put a number here to use another mic.
MIC_INDEX = None


def take_command():
    """Listen to the mic and return the speech as text."""
    r = sr.Recognizer()
    r.pause_threshold = 1

    with sr.Microphone(device_index=MIC_INDEX) as source:
        print("\nPlease wait...")
        r.adjust_for_ambient_noise(source, duration=1)
        print("Speak now. Level:", int(r.energy_threshold))
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            print("Koi awaaz nahi aayi, dubara try karo...")
            return "none"

    print("Recognizing...")
    for language in ("en-in", "hi-in"):
        try:
            query = r.recognize_google(audio, language=language)
            print(f"User said: {query}")
            return query.lower()
        except sr.UnknownValueError:
            continue
        except sr.RequestError as e:
            print(f"[LISTENER ERROR]: {e}")
            return "none"

    print("Say that again please...")
    return "none"