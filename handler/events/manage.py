from json.encoder import ESCAPE
import sys as sys
import pygame as pg
import bimo as bm
from pygame.constants import K_LEFT, K_LSHIFT, K_RIGHT, K_SPACE, K_a, K_d
# Configuracion
import sys_config

# Actions
from handler.events.actions import exit
from handler.events.actions import pause
from handler.events.actions import turn_fullscreen
from handler.events.combinations import read_combinations

from player.movement.movement import movement

# Maps
from menus.map.menu import MAPS


def read_events(game,run,main,paused,restart,screen,x,y,velocity_y,on_ground, pause_menu_state,restart_menu_state,main_menu_state,map_menu_state,show_map_menu,finish_menu_state,finish_level,factor=1.0):

    # Events
    confirm = False
    map_nav = 0

    # Estado del jugador para las animaciones (teclas / dirección / dash)
    player_moving = False
    player_direction = None
    player_dashing = False

    for event in pg.event.get():

        etype = event.type


        # Quit game
        if etype == pg.QUIT:
            game = exit(game)
            return game,run,main,paused,restart,screen,x,y,velocity_y,on_ground, pause_menu_state, restart_menu_state, main_menu_state, map_menu_state, show_map_menu, finish_menu_state, finish_level, player_moving, player_direction, player_dashing

        if etype == pg.MOUSEBUTTONDOWN and not paused and not restart and not main and not show_map_menu and not finish_level:
            if event.button == 1 and on_ground:
                velocity_y = -sys_config.jump_power
                on_ground = False

        if etype == pg.KEYDOWN:
            ekey = event.key

            # Confirm in menu
            if ekey in (pg.K_RETURN, pg.K_KP_ENTER, pg.K_SPACE):
                confirm = True

            # Map menu navigation (one step per key press)
            if show_map_menu:
                if ekey == pg.K_UP:
                    map_nav = -1
                elif ekey == pg.K_DOWN:
                    map_nav = 1

            # JUMP
            if ekey == pg.K_SPACE and on_ground and not paused and not restart and not main and not show_map_menu and not finish_level:
                velocity_y = -sys_config.jump_power
                on_ground = False

            # PAUSE
            if ekey == pg.K_ESCAPE and not restart and not main and not show_map_menu and not finish_level:
                paused = pause(paused)
                return game,run,main,paused,restart,screen,x,y,velocity_y,on_ground, pause_menu_state, restart_menu_state, main_menu_state, map_menu_state, show_map_menu, finish_menu_state, finish_level, player_moving, player_direction, player_dashing

            # BACK from map selection
            if ekey == pg.K_ESCAPE and show_map_menu:
                show_map_menu = False
                run = False
                main = True
                return game,run,main,paused,restart,screen,x,y,velocity_y,on_ground, pause_menu_state, restart_menu_state, main_menu_state, map_menu_state, show_map_menu, finish_menu_state, finish_level, player_moving, player_direction, player_dashing



    # Keys pressed
    kp_keys = pg.key.get_pressed()

    if not paused and not restart and not main and not show_map_menu and not finish_level:

        start_x = x

        # [A] - [D]
        if kp_keys[pg.K_a] :
            dash = read_combinations(kp_keys,[K_LSHIFT, K_a], None)
            x,y = movement(x,y,screen,"LEFT", dash=dash, factor=factor)
        elif kp_keys[pg.K_d]:
            dash = read_combinations(kp_keys,[K_LSHIFT, K_d], None)
            x,y = movement(x,y,screen,"RIGHT", dash=dash, factor=factor)

        # [<-] [->]
        if kp_keys[pg.K_LEFT] :
            dash = read_combinations(kp_keys,[K_LSHIFT, K_LEFT], None)
            x,y = movement(x,y,screen,"LEFT", dash=dash, factor=factor)
        elif kp_keys[pg.K_RIGHT]:
            dash = read_combinations(kp_keys,[K_LSHIFT, K_RIGHT], None)
            x,y = movement(x,y,screen,"RIGHT", dash=dash, factor=factor)

        # La dirección y la inversión de la imagen se deciden aquí, según el
        # movimiento real del jugador durante este frame.
        if x > start_x:
            player_moving = True
            player_direction = "RIGHT"
        elif x < start_x:
            player_moving = True
            player_direction = "LEFT"
        else:
            player_moving = False
            player_direction = None

        # La animación de correr depende de Shift, igual que el dash.
        player_dashing = bool(player_moving and kp_keys[pg.K_LSHIFT])
    else:
        # Main menu
        if main:

            # Up
            if kp_keys[pg.K_UP]:
                if main_menu_state > 0:
                    main_menu_state -= 1

            # Down
            elif kp_keys[pg.K_DOWN]:
                if main_menu_state < 1:
                    main_menu_state += 1



            if confirm:
                if main_menu_state == 0:
                    main = False
                    show_map_menu = True
                    map_menu_state = 0
                if main_menu_state == 1:
                    game = False

        # Map menu
        elif show_map_menu:
            # Up
            if map_nav < 0:
                if map_menu_state > 0:
                    map_menu_state -= 1

            # Down
            elif map_nav > 0:
                if map_menu_state < len(MAPS):
                    map_menu_state += 1

            if confirm:
                if map_menu_state < len(MAPS):
                    show_map_menu = False
                    main = False
                    run = True
                else:
                    show_map_menu = False
                    run = False
                    main = True

        # Pause menu
        if paused:
            # Up
            if kp_keys[pg.K_UP]:
                if pause_menu_state > 0:
                    pause_menu_state -= 1
                    print(pause_menu_state)
            # Down
            elif kp_keys[pg.K_DOWN]:
                if pause_menu_state < 1:
                    pause_menu_state += 1
                    print(pause_menu_state)

            if confirm:
                if pause_menu_state == 0:
                    paused = False
                if pause_menu_state == 1:
                    paused = False
                    run = False
                    main = True

        # Restart Menu
        if restart:
            # Up
            if kp_keys[pg.K_UP]:
                if restart_menu_state > 0:
                    restart_menu_state -= 1
            # Down
            elif kp_keys[pg.K_DOWN]:
                if restart_menu_state < 1:
                    restart_menu_state += 1

            if confirm:
                if restart_menu_state == 0:
                    restart = False
                    main = False
                    run = True
                if restart_menu_state == 1:
                    restart = False
                    run = False
                    main = True

        # Finish level menu
        if finish_level:
            # Up
            if kp_keys[pg.K_UP]:
                if finish_menu_state > 0:
                    finish_menu_state -= 1
            # Down
            elif kp_keys[pg.K_DOWN]:
                if finish_menu_state < 1:
                    finish_menu_state += 1

            if confirm:
                if finish_menu_state == 0:
                    finish_level = False
                    main = False
                    run = False
                    show_map_menu = True
                    map_menu_state = 0
                if finish_menu_state == 1:
                    finish_level = False
                    run = False
                    main = True






    return game,run,main,paused,restart,screen,x,y,velocity_y,on_ground, pause_menu_state, restart_menu_state, main_menu_state, map_menu_state, show_map_menu, finish_menu_state, finish_level, player_moving, player_direction, player_dashing

if __name__ == "__main__":
    pass
