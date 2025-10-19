import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Set up screen dimensions
SCREEN_WIDTH, SCREEN_HEIGHT = 400, 400
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Dice Roller")

# Load dice face images 
dice_images = {
    1: pygame.image.load("dice1.png").convert_alpha(),
    2: pygame.image.load("dice2.png").convert_alpha(),
    3: pygame.image.load("dice3.png").convert_alpha(),
    4: pygame.image.load("dice4.png").convert_alpha(),
    5: pygame.image.load("dice5.png").convert_alpha(),
    6: pygame.image.load("dice6.png").convert_alpha()
}

# Optionally, scale images to fit nicely
IMG_SIZE = 200
for key in dice_images:
    dice_images[key] = pygame.transform.scale(dice_images[key], (IMG_SIZE, IMG_SIZE))

# Function to roll the dice
def roll_dice():
    return random.randint(1, 6)

# Initial face
current_face = roll_dice()







# Pre‑compute the image rect for click detection
img = dice_images[current_face]
img_rect = img.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Detect mouse/touch click within the dice image area
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # Left mouse button usually = button 1
            if event.button == 1:
                # Check if the click position is inside the current dice image rect
                if img_rect.collidepoint(event.pos):
                    current_face = roll_dice()
                    # Update img_rect for the new image
                    img = dice_images[current_face]
                    img_rect = img.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))

    # Fill background
    screen.fill((255, 255, 255))

    # Display current dice face image centered
    screen.blit(img, img_rect)

    # Optionally display number below the image
    font = pygame.font.SysFont(None, 48)
    text = font.render(str(current_face), True, (0, 0, 0))
    text_rect = text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + IMG_SIZE//2 + 30))
    screen.blit(text, text_rect)

    pygame.display.flip()
    pygame.time.delay(100)

pygame.quit()
sys.exit()
