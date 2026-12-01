import sys as sys
import pygame as pg
import time

# Config
import sys_config

from handler.events.manage import read_events
from handler.events.combinations import read_combinations
# Resources
import resources.colors as colors 

#Player
from player.player import player

# Structures
from structures.ground import ground

from structures.enemy import generate_enemies, update_enemies

from structures.floor import generate_floors, update_floors

# Start the game
pg.init()

# Screen
screen = pg.display.set_mode((0,0), pg.FULLSCREEN)          

# Player
psize = sys_config.player_size
x, y = sys_config.start_position(screen)
gravity = 0
on_ground = False

# Camera
camera_y = 0
camera_speed = sys_config.camera_speed

# Clock (FPS) ticks
clock = pg.time.Clock()

game = True

# Enemies
#enemies, enemy_size = generate_enemies(screen)

# floors
floors, floor_w, floor_h = generate_floors(screen)

if game:
    pg.mouse.set_visible(False)

while game:
    # Event management
    game, screen, x, y, gravity, on_ground = read_events(game, screen, x, y, gravity, on_ground)

    # Close the window
    keys = pg.key.get_pressed()
    if read_combinations(
        current=keys,
        expected=[
            pg.K_LALT,
            pg.K_LSHIFT,
            pg.K_x],
        action=lambda: None
    ):
        game = False

    # Add color to screen
    screen.fill(colors.BLACK)

    screen_w, screen_h = screen.get_size()

    # Camera
    target_camera_y = (y + psize / 2) - screen_h // 2
    follow_speed = camera_speed 
    camera_y += (target_camera_y - camera_y) * follow_speed
    camera_y = min(camera_y, 0)

    # Draw ground
    ground(screen, camera_y)

    # Draw floor
    update_floors(floors, floor_w, floor_h, screen, camera_y)

    # Player
    x, y, gravity, on_ground, player_rect = player(x, y, gravity, on_ground, psize, screen,[], camera_y)

    # Enemies
    #update_enemies(enemies, enemy_size, screen, camera_y)


    pg.display.flip()

    # 60 FPS
    clock.tick(sys_config.FPS)

pg.quit()
sys.exit()
