import pygame
from PIL import Image, ImageDraw
import random
import os
from datetime import datetime

# alustetaan
pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Procedural Art Generator")

# kuvioiden generointifunktio
def generate_image():
    img = Image.new("RGB", (SCREEN_WIDTH, SCREEN_HEIGHT), (30, 30, 30))
    draw = ImageDraw.Draw(img)

    for _ in range(100):
        x = random.randint(0, SCREEN_WIDTH)
        y = random.randint(0, SCREEN_HEIGHT)
        size = random.randint(10, 80)
        color = (
            random.randint(50, 255),
            random.randint(50, 255),
            random.randint(50, 255),
        )
        shape = random.choice(["circle", "square", "line"])

        if shape == "circle":
            draw.ellipse([x, y, x + size, y + size], fill=color)

        elif shape == "square":
            draw.rectangle([x, y, x + size, y + size], fill=color)

        elif shape == "line":
            draw.line([x, y, x + size, y + size], fill=color, width=3)

    return img

# pil-kuva pygameksi
def pil_to_pygame(img):
    mode = img.mode
    size = img.size
    data = img.tobytes()
    return pygame.image.fromstring(data, size, mode)

# Luo alkuperäinen kuva kerran
current_image = pil_to_pygame(generate_image())

# Projektin hakemisto (ratkaisu 1)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAVE_DIR = os.path.join(BASE_DIR, "generated_art")
os.makedirs(SAVE_DIR, exist_ok=True)

running = True
while running:
    for event in pygame.event.get():
        # lopetetaan heti jos quit
        if event.type == pygame.QUIT:
            running = False
        # hiiren klikkaus generoi uuden kuvan
        elif event.type == pygame.MOUSEBUTTONDOWN:
            current_image = pil_to_pygame(generate_image())
        # kuvan voi tallentaa itselleen S-näppäimellä
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_s:
                # Muunna pygame Surface takaisin PIL-kuvaksi
                import numpy as np
                surface_array = pygame.surfarray.array3d(current_image)
                pil_img = Image.fromarray(np.transpose(surface_array, (1, 0, 2)))

                # Uniikki nimi timestampilla
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = os.path.join(SAVE_DIR, f"art_{timestamp}.png")
                pil_img.save(filename)
                print(f"Kuva tallennettu: {filename} kansioon generated_art")

    screen.fill((30, 30, 30))
    # kuva ruudulle
    screen.blit(current_image, (0, 0))
    pygame.display.flip()

pygame.quit()