import pygame as pg
import sys_config
import resources.colors as colors
import engine

import random

from tools.json import read

color = colors.DARK_BLUE
def generate_floors(screen, map):
    w = 450
    h = 20
    sw, sh = screen.get_width(), screen.get_height()
    floor_amount = 15
    floors = []

    current_map = read(f"maps/{map}.json")


    try:
        for element in current_map["floor"]:
            x,y = element

            floors.append({
                "x": x,
                "y": y,
                "w": w,
                "h": h,
                "on_ground": False,
            })
    except KeyError:
        pass

    return floors, w, h


def draw_floors(screen, floors, camera_y=0):
    for floor in floors:
        pg.draw.rect(screen, color, (floor["x"], floor["y"] - camera_y, floor["w"], floor["h"]))


def update_floors(floors, w, h, screen, camera_y=0, paused=False):
    # Paused: only draw floors at their last position
    if paused:
        draw_floors(screen, floors, camera_y)
        return

    # Clean old hitbox
    for key in list(engine.hitboxes.keys()):
        if key.startswith("floor"):
            engine.hitboxes.pop(key, None)

    # Draw floors
    draw_floors(screen, floors, camera_y)

    # Save hitboxes
    for i, floor in enumerate(floors):
        engine.add_hitbox(f"floor_{i}", floor["x"], floor["y"], floor["w"], floor["h"])

if __name__ == "__main__":
    pass
