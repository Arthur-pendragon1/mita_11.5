import pygame
import os
import random
import time

# ===============================
# INIT
# ===============================

pygame.init()

# ===============================
# LOAD ASSETS
# ===============================

ASSETS = "assets"

# Set minimal video mode first so convert_alpha() works
pygame.display.set_mode((1, 1))


def load_img(name):
    img = pygame.image.load(os.path.join(ASSETS, name)).convert_alpha()
    return img


idle_img = load_img("idle.png")
blink_img = load_img("blink.png")
talk1_img = load_img("talk1.png")
talk2_img = load_img("talk2.png")
think_img = load_img("think.png")

WIDTH, HEIGHT = idle_img.get_size()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("MITA AI")

clock = pygame.time.Clock()

# ===============================
# STATE SYSTEM
# ===============================

state = "idle"

talk_frame = 0

blink_timer = time.time() + random.randint(3, 6)

is_blinking = False


def set_state(new_state):

    global state

    state = new_state


# ===============================
# DRAW AVATAR
# ===============================

def draw_avatar():

    global talk_frame
    global blink_timer
    global is_blinking

    now = time.time()

    # Blink system
    if now > blink_timer and state == "idle":

        is_blinking = True
        blink_timer = now + random.randint(3, 6)

    if is_blinking:

        screen.blit(blink_img, (0, 0))

        if random.random() < 0.2:
            is_blinking = False

        return

    # State render
    if state == "idle":

        screen.blit(idle_img, (0, 0))

    elif state == "think":

        screen.blit(think_img, (0, 0))

    elif state in ("talk", "talking"):

        if talk_frame % 2 == 0:
            screen.blit(talk1_img, (0, 0))
        else:
            screen.blit(talk2_img, (0, 0))

        talk_frame += 1


# ===============================
# MAIN UI LOOP
# ===============================

def start_ui():

    running = True

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

        screen.fill((0, 0, 0))

        draw_avatar()

        pygame.display.flip()

        clock.tick(10)

    pygame.quit()
