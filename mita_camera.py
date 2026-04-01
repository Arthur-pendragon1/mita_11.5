import cv2
import time
from mita_voice import speak

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

cap = cv2.VideoCapture(0)

last_greet = 0
COOLDOWN = 20


def camera_loop():

    global last_greet

    while True:

        ret, frame = cap.read()

        if not ret:
            continue

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.3,
            minNeighbors=5
        )

        if len(faces) > 0:

            now = time.time()

            if now - last_greet > COOLDOWN:

                print("👁 MITA melihat seseorang")

                speak("Halo, senang bertemu dengan anda")

                last_greet = now
