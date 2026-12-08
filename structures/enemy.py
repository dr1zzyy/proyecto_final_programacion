import random
import time

import pygame as pg

import sys_config
import engine
import resources.colors as colors
from physics.physics import add_physics

def generate_enemies(screen):
    enemy_amount = 10
    w, h = screen.get_width(), screen.get_height()
    size = sys_config.enemy_size
    enemies = []

    for _ in range(enemy_amount):
        x = random.randint(0, w)
        y = random.randint(0, h - size)
        enemies.append({
            "x": x,
            "y": y,
            "gravity": 0,
            "on_ground": False,
        })

    return enemies, size


def draw_enemies(screen, enemies, size, camera_y=0):
    for enemy in enemies:
        pg.draw.rect(screen, colors.RED, (enemy["x"], enemy["y"] - camera_y, size, size))


def update_enemies(enemies, enemy_size, screen, camera_y=0, paused=False):
    # Paused: only draw enemies at their last position
    if paused:
        draw_enemies(screen, enemies, enemy_size, camera_y)
        return

    # Clean old hitbox
    for key in list(engine.hitboxes.keys()):
        if key.startswith("enemy"):
            engine.hitboxes.pop(key, None)

    # Physics
    for enemy in enemies:
        enemy["x"], enemy["y"], enemy["gravity"] = add_physics(
            enemy["x"], enemy["y"], enemy["gravity"]
        )

    # Enemy ground collision
    ground_top = screen.get_height() - sys_config.ground_height
    for enemy in enemies:
        if enemy["y"] + enemy_size >= ground_top:
            enemy["y"] = ground_top - enemy_size
            enemy["gravity"] = 0
            enemy["on_ground"] = True

    # Draw enemies
    draw_enemies(screen, enemies, enemy_size, camera_y)

    # Save hitboxes
    for i, enemy in enumerate(enemies):
        engine.add_hitbox(f"enemy_{i}", enemy["x"], enemy["y"], enemy_size, enemy_size)

if __name__ == "__main__":
    pass
