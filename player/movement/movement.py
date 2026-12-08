import sys as sys
import pygame as pg
import bimo as bm

# Config
import sys_config

def movement(x, y, screen, type: str | None = None, dash: bool = False, factor: float = 1.0):
    w = screen.get_width()
    psize = sys_config.player_size

    if type in ["LEFT", "RIGHT"]:
        speed = sys_config.speed
        if dash:
            speed += sys_config.dash

        if type == "LEFT":
            x -= speed * factor
        elif type == "RIGHT":
            x += speed * factor

        x = max(0, min(x, w - psize))  # clamp al mapa

    return x, y

if __name__ == "__main__":
    pass
