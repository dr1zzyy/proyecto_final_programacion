import sys as sys
import pygame as pg
import time

# Terminal menu
import terminal_menu

# Config
from structures.end_door import generate_door, update_door
import sys_config

from handler.events.manage import read_events
from handler.events.combinations import read_combinations
from handler.events.actions import turn_fullscreen

# Resources
import resources.colors as colors

# Menus
from menus.main_menu.menu import main_menu
from menus.map.menu import map_menu, MAPS
from menus.pause.menu import pause_menu
from menus.restart.menu import pause_menu as restart_menu
from menus.finish_level.menu import finish_menu

#Player
from player.player import player

# Structures
from structures.ground import ground

from structures.back import background

from structures.enemy import generate_enemies, update_enemies

from structures.floor import generate_floors, update_floors
from structures.end_door import generate_door
from structures.custom import generate_customs, update_customs

import structures.lava as lava_module
from structures.lava import lava


# Start the game
pg.init()

# Main menu
show_main_menu = True
main_menu_state = 0

# Map menu
show_map_menu = False
map_menu_state = 0

# Font
font = pg.font.SysFont("liberation_mono", 46, bold=True)

# Screen
screen = pg.display.set_mode((0,0), pg.FULLSCREEN)

# Player
psize = sys_config.player_size
x, y = sys_config.start_position(screen)
gravity = 0
on_ground = False

player_img = pg.image.load("resources/player/static.png").convert_alpha()

# Camera
camera_y = 0
camera_speed = sys_config.camera_speed

# Clock (FPS) ticks
clock = pg.time.Clock()

# GAME
game = True

# run game
run = False

# Pause
paused = False
pause_menu_state = 0

# Restart
restart = False
restart_menu_state = 0

# Finish level
finish_level = False
finish_menu_state = 0

# Enemies
#enemies, enemy_size = generate_enemies(screen)

# Map
map = "alcantarilla"

# floors
floors, floor_w, floor_h = generate_floors(screen, map)

# end_door
door_x, door_y, door_w, door_h = generate_door(screen, map)

# custom
customs = generate_customs(screen, map)


# TIMER

timer_ = pg.time.get_ticks()

if game:
    pg.mouse.set_visible(False)
while game:
    # factor = 1.0 - BASE_FPS
    dt = clock.tick(sys_config.FPS) / 1000
    # movement factor (Everything that moves need this)
    factor = min(dt * sys_config.BASE_FPS, 3.0)

    # Event management
    was_restart = restart
    was_map_menu = show_map_menu
    game,run,show_main_menu,paused,restart,screen, x, y, gravity, on_ground, pause_menu_state, restart_menu_state, main_menu_state, map_menu_state, show_map_menu, finish_menu_state, finish_level, player_moving, player_direction, player_dashing = read_events(game, run,show_main_menu, paused, restart, screen, x, y, gravity, on_ground, pause_menu_state, restart_menu_state, main_menu_state, map_menu_state, show_map_menu, finish_menu_state, finish_level, factor)

    # Map selection: load the chosen map and reset the run
    if was_map_menu and not show_map_menu and run:
        map = MAPS[map_menu_state]
        floors, floor_w, floor_h = generate_floors(screen, map)
        door_x, door_y, door_w, door_h = generate_door(screen, map)
        customs = generate_customs(screen, map)
        x, y = sys_config.start_position(screen)
        gravity = 0
        on_ground = False
        camera_y = 0
        timer_ = pg.time.get_ticks()
        lava_module.current_level = 0

    # Restart: reset the run when "Reiniciar" is chosen in the restart menu
    if was_restart and not restart:
        x, y = sys_config.start_position(screen)
        gravity = 0
        on_ground = False
        camera_y = 0
        timer_ = pg.time.get_ticks()
        lava_module.current_level = 0

    # Close the window
    keys = pg.key.get_pressed()

    if read_combinations(
        current=keys,
        expected=[
            pg.K_LALT,
            pg.K_LSHIFT,
            pg.K_x],
        action=lambda: None
    ):
        game = False

    if show_main_menu:

        pg.mouse.set_visible(True)
        main_menu_state, menu_action = main_menu(screen, state=main_menu_state)
        pg.display.flip()
        clock.tick(sys_config.FPS)

    elif show_map_menu:

        pg.mouse.set_visible(True)
        map_menu(screen, state=map_menu_state)
        pg.display.flip()
        clock.tick(sys_config.FPS)

    elif finish_level:

        pg.mouse.set_visible(True)
        finish_menu(screen, state=finish_menu_state)
        pg.display.flip()
        clock.tick(sys_config.FPS)

    else:

        if not paused and not restart:

            if run:
                pg.mouse.set_visible(False)
                # BACKGROUND
                background(screen, map, camera_y)

                screen_w, screen_h = screen.get_size()

                # Camera
                target_camera_y = (y + psize / 2) - screen_h // 2
                follow_speed = camera_speed
                camera_y += (target_camera_y - camera_y) * follow_speed
                camera_y = min(camera_y, 0)

                # TIMER
                current = pg.time.get_ticks() - timer_ # ms
                seconds = current // 1000 # s
                minutes,seconds = divmod(seconds, 60)
                text_surface = font.render(f"{minutes:02d}:{seconds:02d}", True, (255, 255, 255))

                screen.blit(text_surface, (15, 15))   # x=10, y=10

                # Draw ground
                ground(screen, camera_y)

                # Draw floor
                update_floors(floors, floor_w, floor_h, screen, camera_y)

                # Draw custom structures
                update_customs(customs, screen, camera_y)

                # Draw end_door
                update_door(door_x, door_y, door_w, door_h, screen, camera_y)

                # Player
                x, y, run, restart, finish, gravity, on_ground, player_rect = player(
                    x, y, gravity, on_ground, psize, screen, [], player_img, camera_y, factor,
                    run=run, restart=restart, finish=finish_level,
                    moving=player_moving, direction=player_direction, dashing=player_dashing
                )

                if finish:
                    finish_level = True
                    finish_menu_state = 0

                if not finish and seconds > sys_config.lava_delay:
                    # Lava
                    if not lava(screen, map, camera_y, factor):
                        restart = True

                # Enemies
                #update_enemies(enemies, enemy_size, screen, camera_y)


                pg.display.flip()
        else:

            pg.mouse.set_visible(True)

            # Redraw the last frame (frozen) behind the pause menu
            background(screen, map, camera_y) # BACKGROUND
            ground(screen, camera_y)
            update_floors(floors, floor_w, floor_h, screen, camera_y, paused=True)
            update_customs(customs, screen, camera_y, paused=True)

            x, y, run, restart, finish, gravity, on_ground, player_rect = player(
                x, y, gravity, on_ground, psize, screen, [], player_img, camera_y, factor,
                paused=True, run=run, restart=restart, finish=finish_level,
                moving=False, direction=None, dashing=False
            )

            lava(screen, map, camera_y, factor, paused=True)

            # Enemies
            #update_enemies(enemies, enemy_size, screen, camera_y, paused=True)

            if paused:
                pause_menu(screen, state = pause_menu_state)
            else:
                restart_menu(screen, state = restart_menu_state)
            pg.display.flip()

pg.quit()
sys.exit()

if __name__ == "__main__":
    pass
