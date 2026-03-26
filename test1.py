import sounddevice as sd
import numpy as np
import pygame
import os
import random
import time

# =========================
# Config
# =========================
THRESHOLD = 25
COOLDOWN = 1.0
SOUNDS_FOLDER = "sounds"

# =========================
# Load sounds
# =========================
pygame.mixer.init()

sound_files = [
    os.path.join(SOUNDS_FOLDER, f)
    for f in os.listdir(SOUNDS_FOLDER)
    if f.endswith(".wav") or f.endswith(".mp3")
]

if not sound_files:
    raise Exception("No sound files found in 'sounds/' folder")

# =========================
# Trigger control
# =========================
last_trigger_time = 0

# =========================
# Audio callback
# =========================

def audio_callback(indata, frames, time_info, status):
    global last_trigger_time

    volume_norm = np.linalg.norm(indata) * 10

    # DEBUG: print volume
    print(f"Volume: {volume_norm:.3f}")

    if volume_norm > THRESHOLD:
        current_time = time.time()

        if current_time - last_trigger_time > COOLDOWN:
            last_trigger_time = current_time

            sound_path = random.choice(sound_files)
            print(f"Triggered! Playing: {sound_path}")

            pygame.mixer.music.load(sound_path)
            pygame.mixer.music.play()
# =========================
# Start listening
# =========================
print("Listening for loud sounds (clap)...")

with sd.InputStream(callback=audio_callback):
    while True:
        pass