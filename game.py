import os
import random
import math
import pygame
from os import listdir
from os.path import isfile, join

pygame.init()

pygame.display.set_caption("Zootopia: Wildest Hops")

WIDTH, HEIGHT = 800, 600
FPS = 30

window = pygame.display.set_mode((WIDTH, HEIGHT))

#### Program Functions
def get_background(name):
    ## loads images to create a background
    image = pygame.image.load(join("images", "backgrounds", name))
    _, _, width, height = image.get_rect()

    tiles = []

    for i in range(WIDTH // width + 1):
        for j in range(HEIGHT // height + 1):
            pos = (i * width, j * height)
            tiles.append(pos)

    return tiles, image

def draw(window, background, bg_image):
    ## draws images to end-user display
    for tile in background:
        window.blit(bg_image, tuple(tile))

    pygame.display.update()

#### Main Function
def main(window):
    clock = pygame.time.Clock()
    background, bg_image = get_background("level1_bunnyburrow.jpg")


    run = True

    while run:
        clock.tick(FPS)

        draw(window, background, bg_image)

    pygame.quit()
    quit()


if __name__ == "__main__":
    main(window)