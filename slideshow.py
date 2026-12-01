import pygame
import os

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
running = True

imagePath = os.path.join("assets", "80181649.jpg")
image = pygame.image.load(imagePath)
image = pygame.transform.rotozoom(image, 0, 0.5)

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("white")
    screen.blit(image, (0, 0))

    # flip() the display to put your work on screen
    pygame.display.flip()

pygame.quit()