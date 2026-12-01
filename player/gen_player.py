import sys as sys
import pygame as pg

# Config

def gen_player(xp, yp, w, h, color, father, camera_y=0):
    player = pg.draw.rect(father, color, (xp, yp - camera_y, w, h))

    return player
