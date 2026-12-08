import pygame as pg
# Screen
screen = (1000, 700)
default = True

# Game
FPS = 120
BASE_FPS = 60  # Movement, distances, px, etc. Works with this

# World
gravity_force = 2
ground_height = 10
lava_jump = 15
lava_delay = 2
WORLD_HEIGHT = 5000


# camera_y
camera_speed = 0.2

# Player
player_size = 130
player_hitbox_w = 80
speed = 15
jump_power = 45
dash = 15

# Enemy (test)
enemy_size = 130

def start_position(screen):
    w, h = screen.get_width(), screen.get_height()
    return (w/2,(h-player_size))

if __name__ == "__main__":
    pass
