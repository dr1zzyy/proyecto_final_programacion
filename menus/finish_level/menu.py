import pygame as pg

pg.font.init()
font = pg.font.SysFont("liberation_mono", 26, bold=True)
font_title = pg.font.SysFont("liberation_mono", 40, bold=True)

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

OPTIONS = ["Continuar", "Salir"]


def finish_menu(screen, state=0):
    sw, sh = screen.get_width(), screen.get_height()
    screen.fill(BLACK)

    n = len(OPTIONS)
    state = max(0, min(state, n - 1))

    title = font_title.render("NIVEL COMPLETADO", True, WHITE)
    screen.blit(title, title.get_rect(center=(sw // 2, int(sh * 0.35))))

    btn_w, btn_h, gap = 400, 50, 10
    x = (sw - btn_w) // 2
    start_y = int(sh * 0.5)

    for i, text in enumerate(OPTIONS):
        rect = pg.Rect(x, start_y + i * (btn_h + gap), btn_w, btn_h)
        selected = (i == state)

        if selected:
            pg.draw.rect(screen, WHITE, rect)
            color = BLACK
        else:
            pg.draw.rect(screen, WHITE, rect, 2)
            color = WHITE

        surf = font.render(text, True, color)
        screen.blit(surf, surf.get_rect(center=rect.center))

    return n

if __name__ == "__main__":
    pass
