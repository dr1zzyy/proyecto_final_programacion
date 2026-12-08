import pygame as pg
import sys_config
import resources.colors as colors
import engine

import random

from tools.json import read

color = colors.WHITE
def generate_door(screen, map):
    w = 200
    h = 300

    current_map = read(f"maps/{map}.json")

    x,y = current_map["end_door"]

    return x,y,w,h


def draw_door(screen, x,y,w,h, camera_y=0):
        pg.draw.rect(screen, color, (x, y - camera_y, w, h))


def update_door(x,y,w, h, screen, camera_y=0, paused=False):
    # Paused: only draw floors at their last position
    if paused:
        draw_door(screen, x,y,w,h, camera_y)
        return

    # Clean old hitbox
    for key in list(engine.hitboxes.keys()):
        if key.startswith("end_door"):
            engine.hitboxes.pop(key, None)

    # Draw floors
    draw_door(screen, x,y,w,h, camera_y)

    # Save hitboxes
    engine.add_hitbox("end_door", x,y,w,h)

if __name__ == "__main__":
    pass
