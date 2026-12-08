"""
Estructuras personalizadas.

En maps/<mapa>.json:

    "custom_items": {
        "brick": {
            "image": "resources/maps/void/brick.png",
            "size": [100, 20]
        },
        "wheel": {
            "image": "resources/maps/void/wheel.png",
            "size": [50, 50]
        }
    },
    "custom": [
        {"item": "brick", "position": [0, 900]},
        {"item": "wheel", "x": 700, "y": 860}
    ]

`custom_items` define los tipos (imagen y tamaño) y `custom` coloca
instancias de esos tipos en el mundo.
"""

from pathlib import Path

import pygame as pg

import engine
from tools.json import read


BASE_DIR = Path(__file__).resolve().parents[1]


_IMAGE_CACHE = {}


def _resolve_image_path(route):
    
    path = Path(route.lstrip("/\\"))
    if not path.is_absolute():
        path = BASE_DIR / path
    return path


def _load_image(route, width, height):
    key = (str(route), width, height)
    if key not in _IMAGE_CACHE:
        image = pg.image.load(str(route)).convert_alpha()
        _IMAGE_CACHE[key] = pg.transform.smoothscale(image, (width, height))
    return _IMAGE_CACHE[key]


def _element_position(element):
    # Acepta "position": [x, y] o las claves "x"/"y" por separado.
    position = element.get("position")
    if position is not None:
        x, y = position
    else:
        x = element["x"]
        y = element["y"]
    return x, y


def generate_customs(screen, map):
    current_map = read(f"maps/{map}.json")
    item_defs = current_map.get("custom_items", {})
    customs = []

    for element in current_map.get("custom", []):
        item = item_defs[element["item"]]
        width = int(item["size"][0])
        height = int(item["size"][1])
        x, y = _element_position(element)

        customs.append({
            "x": x,
            "y": y,
            "w": width,
            "h": height,
            "image": _load_image(
                _resolve_image_path(item["image"]), width, height
            ),
        })

    return customs


def draw_customs(screen, customs, camera_y=0):
    for custom in customs:
        screen.blit(custom["image"], (custom["x"], custom["y"] - camera_y))


def update_customs(customs, screen, camera_y=0, paused=False):
    #nly draw customs at their last position
    if paused:
        draw_customs(screen, customs, camera_y)
        return

    # Clean old hitbox
    for key in list(engine.hitboxes.keys()):
        if key.startswith("custom"):
            engine.hitboxes.pop(key, None)

    # Draw customs
    draw_customs(screen, customs, camera_y)

    # Save hitboxes
    for i, custom in enumerate(customs):
        engine.add_hitbox(
            f"custom_{i}", custom["x"], custom["y"], custom["w"], custom["h"]
        )

if __name__ == "__main__":
    pass
