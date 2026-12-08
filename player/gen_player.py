import pygame as pg
from animations.player_animation import PlayerAnimation

animator = None


def gen_player(xp, yp, w, h, color, father, img=None, camera_y=0,run=False, moving=False, direction=None, jumping=False):
    global animator

    if animator is None or animator.psize != w:
        animator = PlayerAnimation(w, idle_img=img)

    animator.update(moving, run, direction, jumping=jumping)
    frame = animator.image()

    draw_x = round(xp + (w - frame.get_width()) / 2)
    draw_y = round(yp + h - frame.get_height() - camera_y)
    father.blit(frame, (draw_x, draw_y))

    player = pg.Rect(xp, yp, w, h)
    return player

if __name__ == "__main__":
    pass
