import os
import random
import math
import pygame

pygame.init()

pygame.display.set_caption("Zootopia: Wildest Hops")

WIDTH, HEIGHT = 800, 600
FPS = 30

window = pygame.display.set_mode((WIDTH, HEIGHT))


def main(window):
    clock = pygame.time.Clock()

    run = True

    while run:
        clock.tick(FPS)

    pygame.quit()
    quit()


if __name__ == "__main__":
    main(window)