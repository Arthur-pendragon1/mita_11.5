import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
os.environ["SDL_AUDIODRIVER"] = "pulseaudio"

import threading
import time

from mita_listen import listen, get_microphone
from mita_brain import process, patrol_interval
from mita_voice import speak
from mita_ui import start_ui, set_state
from mita_camera import camera_loop
from mita_guard import guard_loop


def ai_loop():

    mic = get_microphone()

    print("🎤 MITA siap mendengar...")

    while True:

        try:

            set_state("idle")

            text = listen(mic)

            if text == "":
                continue

            print("👤 Kamu:", text)

            set_state("think")

            response = process(text)

            print("🤖 MITA:", response)

            set_state("talk")

            speak(response)

            set_state("idle")

        except Exception as e:

            print("AI Error:", e)

            time.sleep(1)


def main():

    print("🚀 MITA V11.5 starting...")

    guard_thread = threading.Thread(target=guard_loop, args=(patrol_interval,))
    guard_thread.daemon = True
    guard_thread.start()

    ai_thread = threading.Thread(target=ai_loop)
    ai_thread.daemon = True
    ai_thread.start()

    cam_thread = threading.Thread(target=camera_loop)
    cam_thread.daemon = True
    cam_thread.start()

    start_ui()


if __name__ == "__main__":
    main()
