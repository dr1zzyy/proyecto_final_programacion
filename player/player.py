import sys_config
import engine
import resources.colors as colors
from physics.physics import add_physics
from player.gen_player import gen_player


def player(x, y,gravity, on_ground, psize, screen, enemies, camera_y=0, factor=1.0, paused=False, run=False, restart=False, finish=False):
    # Paused: only draw the player at its last position
    if paused:
        player = gen_player(x, y, psize, psize, colors.GREEN, screen, camera_y)
        return x, y,run,restart,finish,gravity, on_ground, player

    # Player feet
    player_top = y
    player_feet = y + psize

    # Player physics
    x, y, gravity = add_physics(x, y, gravity, factor)

    # Player hitbox
    engine.add_hitbox("player", x, y, psize, psize + 1)

    # Ground Hitbox
    ground_top = screen.get_height() - sys_config.ground_height
    engine.add_hitbox("ground", 0, ground_top, screen.get_width(), sys_config.ground_height)

    # Detect collisions
    collision = engine.detect_collisions("player")

    # ground collision
    if "ground" in collision:
        y = ground_top - psize
        gravity = 0
        on_ground = True
    else:
        on_ground = False

    # lava collision
    if "lava" in collision:
        game = False

    # Floor collision
    floor_hits = [k for k in collision if k.startswith("floor")]
    if floor_hits:
        p = engine.hitboxes["player"]
        e_key = floor_hits[0]
        e = engine.hitboxes[e_key]
        e_index = int(e_key.split("_")[1])

        # Top
        if gravity > 0 and player_feet <= e.top + gravity * factor:
            y = e.top - psize
            gravity = 0
            on_ground = True
        # Down
        elif gravity < 0 and player_top >= e.bottom + gravity * factor:
            y = e.bottom
            gravity = 0
        # Side
        elif p.centerx < e.centerx:
            x = e.left - psize
        else:
            x = e.right

    # end_door
    if "end_door" in collision:
        run = False
        finish = True

    # Enemies
    enemy_hits = [k for k in collision if k.startswith("enemy")]
    if enemy_hits:
        p = engine.hitboxes["player"]
        e_key = enemy_hits[0]
        e = engine.hitboxes[e_key]
        e_index = int(e_key.split("_")[1])

        # Up
        if gravity > 0 and player_feet <= e.top + gravity * factor:
            y = e.top - psize
            gravity = 0
            on_ground = True
            enemies.pop(e_index)
        # Down
        elif gravity < 0 and player_top >= e.bottom + gravity * factor:
            y = e.bottom
            gravity = 0
        # Side
        elif p.centerx < e.centerx:
            x = e.left - psize
        else:
            x = e.right

    # Draw player
    player = gen_player(x, y, psize, psize, colors.GREEN, screen, camera_y)

    return x, y, run,restart,finish,gravity, on_ground, player
