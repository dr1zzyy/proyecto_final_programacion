from pathlib import Path
import pygame as pg
import sys_config
from tools.json import read

BASE_DIR = Path(__file__).resolve().parents[1]
_CACHE = {}


def _load(path, size):
    key = (str(path), size)
    if key not in _CACHE:
        img = pg.image.load(str(path)).convert()
        sw, _ = size
        h = round(img.get_height() * sw / img.get_width())
        _CACHE[key] = pg.transform.smoothscale(img, (sw, h))
    return _CACHE[key]


def background(screen, map, camera_y):
    screen.fill((0, 0, 0))
    back = read(f"maps/{map}.json").get("config", {}).get("background")

    if isinstance(back, str):
        path = BASE_DIR / back.lstrip("/\\")
        img = _load(path, screen.get_size())
        max_scroll = max(img.get_height() - screen.get_height(), 0)
        progress = min(max(-camera_y / sys_config.WORLD_HEIGHT, 0.0), 1.0)
        screen.blit(img, (0, -max_scroll * (1.0 - progress)))
    elif back is not None:
        screen.fill(back)

if __name__ == "__main__":
    pass
