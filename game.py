import os
import random
import math
import pygame
from os import listdir
from os.path import isfile, join

pygame.init()

pygame.display.set_caption("Zootopia: Wildest Hops")

# assigns custom icon to game window
icon = pygame.image.load(join("images", "game_icon.png"))
pygame.display.set_icon(icon)

WIDTH, HEIGHT = 800, 600
FPS = 30
PLAYER_VELOCITY = 7

window = pygame.display.set_mode((WIDTH, HEIGHT))

#### Start Screen Function
def start_screen(window):
    clock = pygame.time.Clock()

    title_font = pygame.font.SysFont("Comic Sans", 75, bold=True)
    subtitle_font = pygame.font.SysFont("Comic Sans", 45)
    controls_font = pygame.font.SysFont("Comic Sans", 20)
    button_font = pygame.font.SysFont("Comic Sans", 35, bold=True)

    play_button = pygame.Rect(WIDTH // 2 - 100, 350, 200, 65)

    waiting = True

    while waiting:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if play_button.collidepoint(event.pos):
                    waiting = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    waiting = False

        ## Background
        window.fill((2, 143, 213))

        ## Game Title
        title = title_font.render("ZOOTOPIA", True, (255, 255, 255))

        subtitle = subtitle_font.render("WILDEST HOPS", True, (220, 103, 48))

        window.blit(title, title.get_rect(center=(WIDTH // 2, 150)))

        window.blit(subtitle, subtitle.get_rect(center=(WIDTH // 2, 210)))

        ## Controls
        controls = controls_font.render("CONTROLS:", True, (106, 56, 138))

        window.blit(controls, controls.get_rect(center=(WIDTH // 2, 260)))

        controls = controls_font.render("MOVE = ARROW KEYS | JUMP = SPACEBAR", True, (106, 56, 138))
        
        window.blit(controls, controls.get_rect(center=(WIDTH // 2, 285)))

        ## Play Button
        pygame.draw.rect(window, (60, 170, 90), play_button, border_radius=15)

        play_text = button_font.render("PLAY", True, (255, 255, 255))

        window.blit(play_text, play_text.get_rect(center=play_button.center))

        pygame.display.update()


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

def flip(sprites):
    ## flips direction of sprites
    return [pygame.transform.flip(sprite, True, False) for sprite in sprites]

def load_sprite_sheets(dir1, dir2, width, height, direction=False):
    ## loads sprite sheets
    path = join("images", dir1, dir2)
    images = [f for f in listdir(path) if isfile(join(path, f))]

    all_sprites = {}

    for image in images:
        sprite_sheet = pygame.image.load(join(path, image)).convert_alpha()

        sprites = []
        for i in range(sprite_sheet.get_width() // width):
            surface = pygame.Surface((width, height), pygame.SRCALPHA, 32)
            rect = pygame.Rect(i * width, 0, width, height)
            surface.blit(sprite_sheet, (0, 0), rect)
            sprites.append(pygame.transform.scale2x(surface))

        if direction:
            all_sprites[os.path.splitext(image)[0] + "_right"] = sprites
            all_sprites[os.path.splitext(image)[0] + "_left"] = flip(sprites)
        else:
            all_sprites[os.path.splitext(image)[0]] = sprites

    return all_sprites

def get_platform(size):
    ## loads Platform class to create surfaces
    path = join("images", "platforms", "level1_dirt.jpg")
    image = pygame.image.load(path).convert_alpha()

    surface = pygame.Surface((size, size), pygame.SRCALPHA, 32)
    rect = pygame.Rect(0, 0, size, size)
    surface.blit(image, (0, 0), rect)

    return pygame.transform.scale2x(surface)

def handle_move(player, objects):
    ## defines character movement/collision
    keys = pygame.key.get_pressed()

    player.x_velocity = 0

    collide_left = collide(player, objects, -PLAYER_VELOCITY * 2)
    collide_right = collide(player, objects, PLAYER_VELOCITY * 2)

    if keys[pygame.K_LEFT] and not collide_left:
        player.left_move(PLAYER_VELOCITY)

    if keys[pygame.K_RIGHT] and not collide_right:
        player.right_move(PLAYER_VELOCITY)

    vertical_collide = vertical_collision(player, objects, player.y_velocity)

    to_check = [collide_left, collide_right, *vertical_collide]

    for obj in to_check:
        if obj and obj.name == "enemy":
            player.take_damage()

def collide(player, objects, dx):
    ## logic for all other collisions
    player.move(dx, 0)
    player.update()

    collided_object = None

    for obj in objects:
        if pygame.sprite.collide_mask(player, obj):
            collided_object = obj
            break

    player.move(-dx, 0)
    player.update()

    return collided_object

def vertical_collision(player, objects, dy):
    ## logic for vertical collision
    collided_objects = []

    for obj in objects:
        if pygame.sprite.collide_mask(player, obj):
            if dy > 0:
                player.rect.bottom = obj.rect.top
                player.landed()

            elif dy < 0:
                player.rect.top = obj.rect.bottom
                player.hit_head()

            collided_objects.append(obj)

    return collided_objects

def check_enemy_collision(player, objects):
    ## logic for when the player collides with an enemy
    for obj in objects:
        if obj.name == "enemy":
            if pygame.sprite.collide_mask(player, obj):
                player.take_damage()

def check_collectible_collision(player, objects):
    for obj in objects:
        if obj.name == "collectible" and not obj.collected:
            if pygame.sprite.collide_mask(player, obj):
                obj.collected = True
                return True

    return False

def draw_health(window, player):
    ## display for player health
    font = pygame.font.SysFont("Comic Sans", 30)

    health_text = font.render(f"HEALTH: {player.health}/{player.max_health}", True, (255, 0, 0))

    window.blit(health_text, (20, 20))

def game_over_screen(window):
    ## creates GAME OVER screen that displays upon player death
    font = pygame.font.SysFont("Comic Sans", 60)
    small_font = pygame.font.SysFont("Comic Sans", 30)

    window.fill((0, 0, 0))

    game_over_text = font.render("GAME OVER", True, (255, 0, 0))

    restart_text = small_font.render("Press ENTER to Try Again", True, (255, 255, 255))

    window.blit(game_over_text, game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40)))
    window.blit(restart_text, restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 40)))

    pygame.display.update()

def draw(window, background, bg_image, player, objects, offset_x):
    ## draws images to end-user display   
    for tile in background:
        window.blit(bg_image, tuple(tile))

    for obj in objects:
        obj.draw(window, offset_x)

    player.draw(window, offset_x)

    draw_health(window, player)

    pygame.display.update()

#### Program Classes
class Player(pygame.sprite.Sprite):
    ## acts as the player for the game
    COLOR = (255, 0, 0)
    SPRITES = load_sprite_sheets("playable_characters", "judy_hopps", 32, 32, True)
    GRAVITY = 0.980665
    ANIMATION_DELAY = 2

    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.x_velocity = 0
        self.y_velocity = 0
        self.mask = None
        self.direction = "left"
        self.animation_count = 0
        self.fall_count = 0
        self.jump_count = 0

        ## player hit counter
        self.hit = False
        self.hit_count = 0

        ## player health system
        self.health = 3
        self.max_health = 3

        ## player damage system
        self.invincible = False
        self.invincible_timer = 0
        self.invincible_duration = 60  ## frames of invincibility
        self.dead = False

    def move(self, dx, dy):
        ## allows the player to move
        self.rect.x += dx
        self.rect.y += dy

    def left_move(self, velocity):
        ## player move to the left
        self.x_velocity = -velocity

        if self.direction != "left":
            self.direction = "left"
            self.animation_count = 0

    def right_move(self, velocity):
        ## player move to the right
        self.x_velocity = velocity

        if self.direction != "right":
            self.direction = "right"
            self.animation_count = 0

    def jump(self):
        ## jump fucntion for the player
        self.y_velocity = -self.GRAVITY * 8
        self.animation_count = 0
        self.jump_count += 1

        if self.jump_count == 1:
            self.fall_count = 0

    def loop(self, fps):
        ## loop function for the player (gravity, health, animation, etc.)
        self.y_velocity += min(1, (self.fall_count / fps) * self.GRAVITY)
        self.move(self.x_velocity, self.y_velocity)

        if self.hit:
            self.hit_count += 1

        if self.hit_count > fps * 2:
            self.hit = False
            self.hit_count = 0

        self.fall_count += 1
        self.update_sprite()

        ## logic for temporary invincibility
        if self.invincible:
            self.invincible_timer += 1
        
            if self.invincible_timer >= self.invincible_duration:
                self.invincible = False
                self.invincible_timer = 0

    def landed(self):
        ## function for when the character lands from a jump
        self.fall_count = 0
        self.y_velocity = 0
        self.jump_count = 0

    def hit_head(self):
        ## function to keep player from clipping through ceilings
        self.count = 0
        self.y_velocity *= -1

    def make_hit(self):
        ## activates hit animation
        self.hit = True
        self.hit_count = 0

    def take_damage(self):
        ## health/damage system for player
        if self.invincible or self.dead:
            return

        self.health -= 1
        self.invincible = True
        self.invincible_timer = 0

        self.make_hit()

        if self.health <= 0:
            self.dead = True

    def update_sprite(self):
        ## updates sprite animation
        sprite_sheet = "idle"

        if self.hit:
            sprite_sheet = "hit"

        if self.x_velocity != 0:
            sprite_sheet = "run"

        sprite_sheet_name = ("judy_hopps_" + sprite_sheet + "_" + self.direction)
        sprites = self.SPRITES[sprite_sheet_name]
        sprite_index = (self.animation_count // self.ANIMATION_DELAY) % len(sprites)
        self.sprite = sprites[sprite_index]
        self.animation_count += 1
        self.update()

    def update(self):
        ## updates player and provides collision logic
        self.rect = self.sprite.get_rect(topleft=(self.rect.x, self.rect.y))
        self.mask = pygame.mask.from_surface(self.sprite)

    def draw(self, win, offset_x):
        ## draws player on the user display
        win.blit(self.sprite, (self.rect.x - offset_x, self.rect.y))

class Object(pygame.sprite.Sprite):
    ## creates objects for the game
    def __init__(self, x, y, width, height, name=None):
        super().__init__()

        self.rect = pygame.Rect(x, y, width, height)
        self.image = pygame.Surface((width, height), pygame.SRCALPHA)
        self.width = width
        self.height = height
        self.name = name

    def draw(self, win, offset_x):
        ## draws image of the object for the user display
        win.blit(self.image, (self.rect.x - offset_x, self.rect.y))


class Platform(Object):
    ## creates platform block for the game (surfaces, walls, etc.)
    def __init__(self, x, y, size):
        super().__init__(x, y, size, size)

        platform = get_platform(size)
        self.image.blit(platform, (0, 0))
        self.mask = pygame.mask.from_surface(self.image)

class Enemy(Object):
    ## creates enemies for the game
    ANIMATION_DELAY = 4
    VELOCITY = 2

    def __init__(self, x, y, width, height, patrol_distance=200):
        super().__init__(x, y, width, height, "enemy")

        path = join("images", "enemies", "level1_sheep_cop.png")
        self.image = pygame.image.load(path).convert_alpha()
        self.image = pygame.transform.scale2x(self.image)

        self.rect = self.image.get_rect(topleft=(x, y))

        self.mask = pygame.mask.from_surface(self.image)

        self.start_x = x
        self.end_x = x + patrol_distance
        self.x_velocity = self.VELOCITY

        self.animation_count = 0

    def loop(self):
        ## loop logic for enemies
        self.rect.x += self.x_velocity

        if self.rect.x >= self.end_x:
            self.x_velocity = -self.VELOCITY
        elif self.rect.x <= self.start_x:
            self.x_velocity = self.VELOCITY

        self.animation_count += 1

    def draw(self, win, offset_x):
        ## draws enemy for the user display
        win.blit(self.image, (self.rect.x - offset_x, self.rect.y))

class Collectible(Object):
    ## creates collectible items to complete the levels
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, "collectible")

        path = join("images", "items", "carrot_recorder_pen_item.png")
        self.image = pygame.image.load(path).convert_alpha()

        self.image = pygame.transform.scale(self.image, (width, height))

        self.rect = self.image.get_rect(topleft=(x, y))
        self.mask = pygame.mask.from_surface(self.image)

        self.collected = False

    def draw(self, win, offset_x):
        if not self.collected:
            win.blit(self.image, (self.rect.x - offset_x, self.rect.y))

#### Main Function
def main(window):
    start_screen(window)

    clock = pygame.time.Clock()
    background, bg_image = get_background("level1_bunnyburrow.jpg")

    platform_size = 96

    player = Player(100, 100, 50, 50)
    enemy = Enemy(100, HEIGHT - platform_size - 64, 16, 32, patrol_distance=300)

    carrot_recorder_pen = Collectible(1200, HEIGHT - platform_size - 80, 40, 40)


    floor = [
        Platform(i * platform_size, HEIGHT - platform_size, platform_size)
        for i in range(-WIDTH // platform_size, (WIDTH * 2) // platform_size)
    ]

    objects = [
        *floor,
        Platform(0, HEIGHT - platform_size * 2, platform_size),
        Platform(platform_size * 3, HEIGHT - platform_size * 3, platform_size),
        enemy,
        carrot_recorder_pen
    ]

    offset_x = 0
    scroll_area_width = 200

    run = True

    while run:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and player.jump_count < 2 and not player.dead:
                    player.jump()

                if event.key == pygame.K_RETURN and player.dead:
                    main(window)
                    return

        if player.dead:
            game_over_screen(window)
            continue

        player.loop(FPS)
        enemy.loop()

        handle_move(player, objects)
        check_enemy_collision(player, objects)

        draw(window, background, bg_image, player, objects, offset_x)

        if (
            (player.rect.right - offset_x >= WIDTH - scroll_area_width)
            and player.x_velocity > 0
        ) or (
            (player.rect.left - offset_x <= scroll_area_width)
            and player.x_velocity < 0
        ):
            offset_x += player.x_velocity

    pygame.quit()
    quit()


if __name__ == "__main__":
    main(window)
