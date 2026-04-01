import speech_recognition as sr

recognizer = sr.Recognizer()

# Noise filter
recognizer.energy_threshold = 500
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8


def get_microphone():
    return sr.Microphone()


def recognize(audio, lang):

    try:
        text = recognizer.recognize_google(audio, language=lang)
        return text.lower()

    except:
        return None


def listen(mic):

    with mic as source:

        print("🎤 MITA listening...")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=6
            )

        except:
            return ""

    # Indonesia
    text = recognize(audio, "id-ID")

    if text and len(text) > 2:
        print("🌏 Indonesian detected")
        return text

    # English
    text = recognize(audio, "en-US")

    if text and len(text) > 2:
        print("🌎 English detected")
        return text

    return ""
