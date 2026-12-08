import os
import random
import math
import pygame
from os import listdir
from os.path import isfile, join

pygame.init()

## adding music
pygame.mixer.init()
current_music = None

pygame.display.set_caption("Zootopia: Wildest Hops")

## assigns custom icon to game window
icon = pygame.image.load(join("images", "game_icon.png"))
pygame.display.set_icon(icon)

WIDTH, HEIGHT = 800, 600
FPS = 30
PLAYER_VELOCITY = 7

#### Game Levels
LEVELS = [    
    {
        "background": "level1_bunnyburrow.jpg",
        "player_folder": "judy_hopps",
        "player_start": (75, HEIGHT - 96 - 64),

        ## enemy positions
        "enemies": [
            {
                "image": "level1_sheep_cop.png",
                "start": (150, HEIGHT - 96 - 64),
                "patrol": 150
            },

            {
                "image": "level1_sheep_cop.png",
                "start": (585, HEIGHT - 96 - 64),
                "patrol": 150
            }
        ],

        ## collectible position
        "collectible_image": "carrot_recorder_pen_item.png",
        "collectible_position": (1248, 160),

        "platform_image": "level1_dirt.jpg",

        ## platforms for level structure
        "platforms": [
            (384, HEIGHT - 96 * 2),      # Platform 1
            (576, HEIGHT - 96 * 3),      # Platform 2
            (672, HEIGHT - 96 * 3),      # Platform 3
            (864, HEIGHT - 96 * 2),      # Platform 4
            (1152, (HEIGHT - 96 * 3) - 32),      # Platform 5
            (1248, (HEIGHT - 96 * 3) - 32)      # Platform 6
        ]
    },

    {
        "background": "level2_zootopia.jpg",
        "player_folder": "nick_wilde",
        "player_start": (100, HEIGHT - 96 - 64),

        ## enemy positions
        "enemies": [
            {
                "image": "level2_chevre.png",
                "start": (580, HEIGHT - 96 - 64),
                "patrol": 140
            },

            {
                "image": "level2_chevre.png",
                "start": (875, (HEIGHT - 96 * 4)- 114),
                "patrol": 200
            },

            {
                "image": "level1_sheep_cop.png",
                "start": (810, HEIGHT - 96 - 64),
                "patrol": 200
            },

            {
                "image": "level1_sheep_cop.png",
                "start": (1200, HEIGHT - 96 - 64),
                "patrol": 150
            }
        ],

        ## collectible position
        "collectible_image": "pawpsicle_item.png",
        "collectible_position": (1700, (HEIGHT - 96 * 4) - 114),

        "platform_image": "level2_concrete.jpg",

        ## platform block positions
        "platforms": [
            (192, HEIGHT - 96 * 2),  ## Platform 1
            (288, HEIGHT - 96 * 2),  ## Platform 2
            (576, HEIGHT - 96 * 3),  ## Platform 3
            (672, HEIGHT - 96 * 3),  ## Platform 4
            (848, (HEIGHT - 96 * 4) - 50),  ## Platform 5
            (944, (HEIGHT - 96 * 4) - 50),  ## Platform 6
            (1040, (HEIGHT - 96 * 4) - 50),  ## Platform 7
            (1300, HEIGHT - 96 * 3),  ## Platform 8

            ## extra floor blocks
            (1780, HEIGHT - 96),
            (1876, HEIGHT - 96),
            (1972, HEIGHT - 96)
        ]
    },


    {
        "background": "level3_lynxley_mansion.jpg",
        "player_folder": "judy_hopps",
        "player_start": (100, HEIGHT - 96 - 64),

        ## enemy positions
        "enemies": [
            {
                "image": "level3_milton_lynxley.png",
                "start": (400, HEIGHT - 96 - 64),
                "patrol": 180
            },

            {
                "image": "level3_milton_lynxley.png",
                "start": (780, HEIGHT - 96 - 64),
                "patrol": 200
            },

            {
                "image": "level3_milton_lynxley.png",
                "start": (1250, (HEIGHT - 96 * 4) - 64),
                "patrol": 125
            }
        ],

        ## collectible position
        "collectible_image": "lynxley_journal_item.png",
        "collectible_position": (1086, (HEIGHT - 96 * 5) - 114),

        "platform_image": "level3_ice.jpg",

        ## platform block positions
        "platforms": [
            (288, HEIGHT - 96 * 2),       ## Platform 1
            (480, HEIGHT - 96 * 3),       ## Platform 2
            (576, HEIGHT - 96 * 3),       ## Platform 3
            (1056, HEIGHT - 96 * 3),      ## Platform 4
            (1248, HEIGHT - 96 * 4),      ## Platform 5
            (1344, HEIGHT - 96 * 4),      ## Platform 6
        ]
    },

    {
        "background": "level4_weatherwall.jpg",
        "player_folder": "nick_wilde",
        "player_start": (100, HEIGHT - 96 - 64),

        ## enemy positions
        "enemies": [
            {
                "image": "level4_pawbert.png",
                "start": (500, HEIGHT - 96 - 64),
                "patrol": 180
            },

            {
                "image": "level4_pawbert.png",
                "start": (700, (HEIGHT - 96 * 4) - 64),
                "patrol": 80
            },

            {
                "image": "level4_pawbert.png",
                "start": (1162, (HEIGHT - 96 * 3) - 64),
                "patrol": 100
            },

            {
                "image": "level3_milton_lynxley.png",
                "start": (2500, (HEIGHT - 96) - 64),
                "patrol": 100
            },

            {
                "image": "level4_pawbert.png",
                "start": (-192, (HEIGHT - 96) - 64),
                "patrol": 200
            },

            {
                "image": "level4_pawbert.png",
                "start": (-650, (HEIGHT - 96) - 64),
                "patrol": 80
            },
        ],

        ## collectible location
        "collectible_image": "antivenom_pen_item.png",
        "collectible_position": (-672, HEIGHT - 96 * 6),

        "platform_image": "level3_ice.jpg",

        ## platform positions
        "platforms": [
            (288, HEIGHT - 96 * 2),
            (384, HEIGHT - 96 * 2),
            (384, HEIGHT - 96 * 3),
            (672, HEIGHT - 96 * 4),
            (768, HEIGHT - 96 * 4),
            (960, (HEIGHT - 96 * 4) - 50),
            (1056, (HEIGHT - 96 * 4) - 50),
            (1152, HEIGHT - 96 * 3),
            (1248, HEIGHT - 96 * 3),
            (1440, HEIGHT - 96 * 2),
            (1700, HEIGHT - 96),
            (1796, HEIGHT - 96),
            (2180, HEIGHT - 96),
            (2468, HEIGHT - 96),
            (2564, HEIGHT - 96),
            (2660, HEIGHT - 96),

            ## left-side platforms
            (288, HEIGHT - 96 * 5),
            (192, HEIGHT - 96 * 5),
            (-192, HEIGHT - 96 * 5),
            (-480, HEIGHT - 96 * 4)
        ]
    }
]

#### Levels Music List
LEVEL_MUSIC = [
    "level_1.mp3",
    "level_2.mp3",
    "level_3.mp3",
    "level_4.mp3"
]

window = pygame.display.set_mode((WIDTH, HEIGHT))

#### Music Functions
def play_music(filename, volume=0.5):
    global current_music
    
    path = join("music", filename)

    # fixes bug where music plays repeatedly/overlaps
    if pygame.mixer.music.get_busy() and current_music == filename:
        return

    pygame.mixer.music.load(path)
    pygame.mixer.music.set_volume(volume)
    pygame.mixer.music.play(-1)

    current_music = filename


def stop_music():
    ## stops music from playing
    pygame.mixer.music.stop()

    global current_music
    current_music = None

#### Start Screen Function
def start_screen(window):
    play_music("start.mp3", 0.3)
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
                    stop_music()
                    waiting = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    stop_music()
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

        controls = controls_font.render("(Press SPACEBAR twice in a row to double-jump)", True, (106, 56, 138))
                
        window.blit(controls, controls.get_rect(center=(WIDTH // 2, 310)))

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

def get_platform(size, platform_image):
    ## loads Platform class to create surfaces
    path = join("images", "platforms", platform_image)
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

    vertical_collision(player, objects, player.y_velocity)


def collide(player, objects, dx):
    player.move(dx, 0)
    player.update()

    collided_object = None

    for obj in objects:
        if not isinstance(obj, Platform):
            continue

        if pygame.sprite.collide_mask(player, obj):
            collided_object = obj
            break

    player.move(-dx, 0)
    player.update()

    return collided_object

def vertical_collision(player, objects, dy):
    collided_objects = []

    for obj in objects:
        ## fixes bug so that only platforms affect vertical collisions
        if not isinstance(obj, Platform):
            continue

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
    ## checks whether the player collides with an enemy
    for obj in objects:
        if isinstance(obj, Enemy):
            if pygame.sprite.collide_mask(player, obj):
                player.take_damage()

def check_collectible_collision(player, objects):
    for obj in objects:
        if isinstance(obj, Collectible) and not obj.collected:
            # wider hitbox for collectibles
            collectible_hitbox = obj.rect.inflate(30, 30)

            if player.rect.colliderect(collectible_hitbox):
                obj.collected = True
                return True
    return False

def game_over_screen(window):
    ## creates GAME OVER screen that displays upon player death
    play_music("game_over.mp3", 0.3)
    font = pygame.font.SysFont("Comic Sans", 60)
    small_font = pygame.font.SysFont("Comic Sans", 30)

    window.fill((0, 0, 0))

    game_over_text = font.render("GAME OVER", True, (255, 0, 0))

    restart_text = small_font.render("Press ENTER to Try Again", True, (255, 255, 255))

    window.blit(game_over_text, game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40)))
    window.blit(restart_text, restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 40)))

    pygame.display.update()

def level_complete_screen(window):
    play_music("level_complete.mp3", 0.3)
    font = pygame.font.SysFont("Comic Sans", 55, bold=True)
    small_font = pygame.font.SysFont("Comic Sans", 30)

    window.fill((100, 190, 120))

    complete_text = font.render("LEVEL COMPLETE!", True, (255, 255, 255))
    message = small_font.render("Great job!", True, (255, 255, 100))
    continue_text = small_font.render("Press ENTER to continue", True, (255, 255, 255))

    window.blit(complete_text, complete_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 70)))
    window.blit(message, message.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
    window.blit(continue_text, continue_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 70)))

    pygame.display.update()

def victory_screen(window):
    play_music("you_won.mp3", 0.3)
    ## final victory screen, displays after completing level 4
    font = pygame.font.SysFont("Comic Sans", 75, bold=True)
    small_font = pygame.font.SysFont("Comic Sans", 30)

    window.fill((106, 56, 138))

    victory_text = font.render("YOU WON!", True, (220, 103, 48))
    message = small_font.render("Congratulations! You completed all 4 levels!", True, (255, 255, 255))

    restart_text = small_font.render("Press ENTER to Play Again", True, (255, 255, 255))
    quit_text = small_font.render("Press ESC to Quit", True, (255, 255, 255))

    window.blit(victory_text, victory_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 100)))
    window.blit(message, message.get_rect(center=(WIDTH // 2, HEIGHT // 2)))

    window.blit(restart_text, restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 70)))
    window.blit(quit_text, quit_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 120)))
    
    pygame.display.update()

def create_level(level_number):
    ## function to create the different levels for the game
    level_data = LEVELS[level_number]

    background, bg_image = get_background(level_data["background"])

    platform_size = 96

    player = Player(level_data["player_start"][0], level_data["player_start"][1], 50, 50, level_data["player_folder"])
    enemies = []

    ## new logic to import multiple enemies:
    for enemy_data in level_data["enemies"]:
        enemy = Enemy(
            enemy_data["start"][0],
            enemy_data["start"][1],
            16,
            32,
            enemy_data["patrol"],
            enemy_data["image"]
        )

        enemies.append(enemy)

    collectible = Collectible(level_data["collectible_position"][0], level_data["collectible_position"][1], 40, 40, level_data["collectible_image"])

    platform_image = level_data["platform_image"]

    floor = [
        Platform(
            i * platform_size,
            HEIGHT - platform_size,
            platform_size,
            platform_image
        )
        for i in range(
            -WIDTH // platform_size,
            (WIDTH * 2) // platform_size
        )
    ]

    platforms = [
        Platform(x, y, platform_size, platform_image)
        for x, y in level_data["platforms"]
    ]

    objects = [
        *floor,
        *platforms,
        *enemies,
        collectible
    ]

    return background, bg_image, player, objects

def draw(window, background, bg_image, player, objects, offset_x):
    ## draws images to end-user display   
    for tile in background:
        window.blit(bg_image, tuple(tile))

    for obj in objects:
        obj.draw(window, offset_x)

    player.draw(window, offset_x)

    pygame.display.update()

#### Program Classes
class Player(pygame.sprite.Sprite):
    ## acts as the player for the game
    COLOR = (255, 0, 0)
    SPRITES = None
    GRAVITY = 0.980665
    ANIMATION_DELAY = 2

    def __init__(self, x, y, width, height, character_folder="judy_hopps"):
        ## initializes player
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
        self.health = 2
        self.max_health = 2

        ## player damage system
        self.invincible = False
        self.invincible_timer = 0
        self.invincible_duration = 60  ## frames of invincibility
        self.dead = False

        ## load character sprite logic
        self.character_folder = character_folder
        self.SPRITES = load_sprite_sheets("playable_characters", character_folder, 32, 32, True)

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

        sprite_sheet_name = (self.character_folder + "_" + sprite_sheet + "_" + self.direction)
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
    def __init__(self, x, y, size, platform_image):
        super().__init__(x, y, size, size)

        platform = get_platform(size, platform_image)
        self.image.blit(platform, (0, 0))
        self.mask = pygame.mask.from_surface(self.image)

class Enemy(Object):
    ## creates enemies for the game
    ANIMATION_DELAY = 4
    VELOCITY = 2

    def __init__(self, x, y, width, height, patrol_distance=200, enemy_image="level1_sheep_cop.png"):
        super().__init__(x, y, width, height, "enemy")

        path = join("images", "enemies", enemy_image)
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
    def __init__(self, x, y, width, height, collectible_image="carrot_recorder_pen_item.png"):
        super().__init__(x, y, width, height, "collectible")

        path = join("images", "items", collectible_image)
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

    current_level = 0
    total_levels = len(LEVELS)

    while current_level < total_levels:
        play_music(LEVEL_MUSIC[current_level], 0.3)
        background, bg_image, player, objects = create_level(current_level)

        offset_x = 0
        scroll_area_width = 200

        level_complete = False
        run = True

        while run:
            clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE and player.jump_count < 2:
                        player.jump()

            if level_complete:
                if current_level == total_levels - 1:
                    victory_screen(window)

                    keys = pygame.key.get_pressed()

                    if keys[pygame.K_RETURN]:
                        return main(window)

                    if keys[pygame.K_ESCAPE]:
                        pygame.quit()
                        return

                else:
                    level_complete_screen(window)

                    keys = pygame.key.get_pressed()

                    if keys[pygame.K_RETURN]:
                        current_level += 1
                        run = False
                continue

            if player.dead:
                game_over_screen(window)

                keys = pygame.key.get_pressed()

                if keys[pygame.K_RETURN]:
                    return main(window)

                continue

            player.loop(FPS)

            ## kills player if they fall off the map
            if player.rect.top > HEIGHT:
                player.dead = True

            for obj in objects:
                if isinstance(obj, Enemy):
                    obj.loop()

            handle_move(player, objects)
            check_enemy_collision(player, objects)

            if check_collectible_collision(player, objects):
                level_complete = True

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
    return


if __name__ == "__main__":
    main(window)
