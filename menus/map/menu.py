import pygame as pg
from pathlib import Path

pg.font.init()
font = pg.font.SysFont("liberation_mono", 26, bold=True)

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

MAPS_DIR = Path(__file__).resolve().parents[2] / "maps"
MAPS = sorted((path.stem for path in MAPS_DIR.glob("*.json")), reverse=True)


def map_menu(screen, background=None, selected=0, state=0):
    sw, sh = screen.get_width(), screen.get_height()
    screen.fill(BLACK)

    n_maps = len(MAPS)
    n = n_maps + 1
    state = max(0, min(state, n - 1))

    btn_w, btn_h, gap = 400, 50, 10
    total_h = n_maps * btn_h + (n_maps - 1) * gap
    start_y = (sh - total_h) // 2
    x = (sw - btn_w) // 2

    for i, name in enumerate(MAPS):
        rect = pg.Rect(x, start_y + i * (btn_h + gap), btn_w, btn_h)
        selected_this = (i == state)
        if selected_this:
            pg.draw.rect(screen, WHITE, rect)
            color = BLACK
        else:
            pg.draw.rect(screen, WHITE, rect, 2)
            color = WHITE
        surf = font.render(name.capitalize(), True, color)
        screen.blit(surf, surf.get_rect(center=rect.center))

    # Back button
    margin = 20
    back_rect = pg.Rect(margin, sh - btn_h - margin, 160, btn_h)
    selected_back = (state == n_maps)

    if selected_back:
        pg.draw.rect(screen, WHITE, back_rect)
        color = BLACK
    else:
        pg.draw.rect(screen, WHITE, back_rect, 2)
        color = WHITE
    surf = font.render("Volver", True, color)
    screen.blit(surf, surf.get_rect(center=back_rect.center))

    return n

if __name__ == "__main__":
    pass
