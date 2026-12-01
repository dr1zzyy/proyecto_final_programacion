import sys as sys
import pygame as pg
import bimo as bm
from pygame.constants import K_LSHIFT, K_SPACE, K_a, K_d
# Configuracion
import sys_config

# Actions
from handler.events.actions import exit
from handler.events.actions import turn_fullscreen
from handler.events.combinations import read_combinations

from player.movement.movement import movement


def read_events(game,screen,x,y,velocity_y,on_ground):

    # Events
    for event in pg.event.get():

        etype = event.type


        # Quit game
        if etype == pg.QUIT:
            game = exit(game)
            return game, screen,x,y,velocity_y,on_ground

        if etype == pg.MOUSEBUTTONDOWN:
            if event.button == 1 and on_ground:
                velocity_y = -sys_config.jump_power
                on_ground = False

        if etype == pg.KEYDOWN:
            ekey = event.key

            if ekey == pg.K_SPACE and on_ground:
                velocity_y = -sys_config.jump_power
                on_ground = False




    # Keys pressed
    kp_keys = pg.key.get_pressed()

    if kp_keys[pg.K_a] :
        if read_combinations(kp_keys,[K_LSHIFT, K_a], None):
            x,y = movement(x,y,screen,"LEFT", dash=True)
        else:
            x,y = movement(x,y,screen,"LEFT", dash=False)
    elif kp_keys[pg.K_d]:
        if read_combinations(kp_keys,[K_LSHIFT, K_d], None):
            x,y = movement(x,y,screen,"RIGHT", dash=True)
        else:
            x,y = movement(x,y,screen,"RIGHT", dash=False)

    return game,screen,x,y,velocity_y,on_ground
