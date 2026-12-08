import pygame as pg
import sys_config

from resources import colors

def ground(screen, camera_y=0):
    w, h = screen.get_width(), screen.get_height()
    width = w
    height = sys_config.ground_height
    x = 0
    y = h - height
    pg.draw.rect(screen, colors.BLACK, (x, y - camera_y, width, height))

if __name__ == "__main__":
    pass
