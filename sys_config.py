import pygame as pg
# Screen
MSW = 1000
MSH = 700
default = True

# Game
FPS = 60

# World
gravity_force = 2
ground_height = 10
WORLD_HEIGHT = 5000 

# camera_y 
camera_speed = 0.2

# Player
player_size = 130
speed = 15
jump_power = 45
dash = 15

# Enemy (test)
enemy_size = 130

def start_position(screen):
    w, h = screen.get_width(), screen.get_height()
    return (w/2,h/2)
