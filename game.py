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
PLAYER_VELOCITY = 5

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

def handle_move(player):
    keys = pygame.key.get_pressed()

    player.x_velocity = 0

def draw(window, background, bg_image, player, offset_x):
    ## draws images to end-user display
    for tile in background:
        window.blit(bg_image, tuple(tile))

    player.draw(window, offset_x)

    pygame.display.update()

#### Program Classes
class Player(pygame.sprite.Sprite):
    ## creates the player for the game
    COLOR = (255, 0, 0)

    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.x_velocity = 0
        self.y_velocity = 0
        self.direction = "left"

    def move(self, dx, dy):
        self.rect.x += dx
        self.rect.y += dy

    def left_move(self, velocity):
        self.x_velocity = -velocity

    def right_move(self, velocity):
        self.x_velocity = velocity

        if self.direction != "right":
            self.direction = "right"
            self.animation_count = 0

    def loop(self):
        self.move(self.x_velocity, self.y_velocity)


    def draw(self, win, offset_x):
        win.blit(self, (self.rect.x - offset_x, self.rect.y))

#### Main Function
def main(window):
    clock = pygame.time.Clock()
    background, bg_image = get_background("level1_bunnyburrow.jpg")

    player = Player(100, 100, 50, 50)
    offset_x = 0

    run = True

    while run:
        clock.tick(FPS)

        player.loop()

        draw(window, background, bg_image, player, offset_x)

    pygame.quit()
    quit()


if __name__ == "__main__":
    main(window)