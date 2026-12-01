import sys_config
import engine
import resources.colors as colors
from physics.physics import add_physics
from player.gen_player import gen_player


def player(x, y, gravity, on_ground, psize, screen, enemies, camera_y=0):
    # Pies del jugador antes de aplicar la física
    player_top = y
    player_feet = y + psize

    # Física del jugador
    x, y, gravity = add_physics(x, y, gravity)

    # Hitboxes del jugador y del suelo
    ground_top = screen.get_height() - sys_config.ground_height
    engine.add_hitbox("player", x, y, psize, psize)
    engine.add_hitbox("ground", 0, ground_top, screen.get_width(), sys_config.ground_height)

    # Detectar colisiones del jugador
    collision = engine.detect_collisions("player")

    # Colisión con el suelo
    if "ground" in collision:
        y = ground_top - psize
        gravity = 0
        on_ground = True
    else:
        on_ground = False

    # Floor collision
    floor_hits = [k for k in collision if k.startswith("floor")]
    if floor_hits:
        p = engine.hitboxes["player"]
        e_key = floor_hits[0]
        e = engine.hitboxes[e_key]
        e_index = int(e_key.split("_")[1])

        # Pisar al enemigo
        if gravity > 0 and player_feet <= e.top + gravity:
            y = e.top - psize
            gravity = 0
            on_ground = True
        # Golpe por abajo
        elif gravity < 0 and player_top >= e.bottom + gravity:
            y = e.bottom
            gravity = 0
        # Golpe lateral
        elif p.centerx < e.centerx:
            x = e.left - psize
        else:
            x = e.right

    # Colisión con enemigos
    enemy_hits = [k for k in collision if k.startswith("enemy")]
    if enemy_hits:
        p = engine.hitboxes["player"]
        e_key = enemy_hits[0]
        e = engine.hitboxes[e_key]
        e_index = int(e_key.split("_")[1])

        # Pisar al enemigo
        if gravity > 0 and player_feet <= e.top + gravity:
            y = e.top - psize
            gravity = 0
            on_ground = True
            enemies.pop(e_index)
        # Golpe por abajo
        elif gravity < 0 and player_top >= e.bottom + gravity:
            y = e.bottom
            gravity = 0
        # Golpe lateral
        elif p.centerx < e.centerx:
            x = e.left - psize
        else:
            x = e.right

    # Dibujar jugador
    player = gen_player(x, y, psize, psize, colors.GREEN, screen, camera_y)

    return x, y, gravity, on_ground, player
