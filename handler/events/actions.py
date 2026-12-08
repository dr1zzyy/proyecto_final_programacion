import sys as sys
import pygame as pg
import bimo as bm

# Config
import sys_config

# Resources
import resources.colors as colors

# Player
from player.player import player

fullscreen = sys_config.default
MSW, MSH = sys_config.screen
W = MSW
H = MSH

#PLAYER
psize = sys_config.player_size

# Close the window and finish the game
def exit(game):
    game = False
    return game

# Pause the game
def pause(paused):
    if paused == True:
        paused = False
    elif paused == False:
        paused = True
    return paused

# Turn on/off fullscreen
def turn_fullscreen(game, screen):
    global fullscreen
    fullscreen = not fullscreen
    if fullscreen:
        screen = pg.display.set_mode((0, 0), pg.FULLSCREEN)
    else:
        screen = pg.display.set_mode((W, H))
    return screen

# --- DESACTIVADO: lógica para cambiar x,y al minimizar pantalla ---

# def clean_screen(game,screen):
#     screen.fill(colors.DARK_BLUE)
#
# def resize_screen(game, screen, fullscreen):
#     if not fullscreen:
#         clean_screen(game, screen)
#         x,y = sys_config.start_position(screen)
#         player(x/2, y/2, psize/2, psize/2, colors.GREEN, screen)
#     else:
#         clean_screen(game, screen)
#         w,h = sys_config.start_position(screen)
#         player(w, h, psize, psize, colors.GREEN, screen)
#     return screen

if __name__ == "__main__":
    pass
