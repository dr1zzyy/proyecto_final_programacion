import pygame as pg
import sys_config
import json
import time

from tools.json import read, read_default_map_config

import resources.colors as colors

import engine

current_level = 0

def gen_lava(screen, map, camera_y,factor, paused=False):

    global current_level

    current_map = read(f"maps/{map}.json")
    w, h = screen.get_width(), screen.get_height()

    try:
        lava = current_map["config"]["lava"]

        if not lava:
            return [None]

        speed     = (current_map["config"]["speed"])
        color     = current_map["config"]["lava_color"]
    except KeyError:
        lava,color,speed = read_default_map_config()

    lava_jump = (sys_config.lava_jump * (speed/100))*factor

    x = 0
    world_y = h - current_level
    screen_y = world_y - camera_y

    lava_ = pg.draw.rect(screen, color, (x, screen_y, w, current_level))

    # Paused lava
    if not paused:
        engine.add_hitbox("lava", x, world_y, w, current_level)

        current_level += lava_jump

    return lava_,x,world_y,w,current_level

def lava(screen, map, camera_y=0, factor:float = 1.0, paused=False):
    gen_lava(screen,map,camera_y,factor, paused)

    if paused:
        return True

    collision = engine.detect_collisions("lava")

    if "player" in collision:
        return False
    else:
        return True

if __name__ == "__main__":
    pass
