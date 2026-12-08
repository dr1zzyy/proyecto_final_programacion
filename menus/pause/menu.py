import pygame as pg

pg.font.init()
font       = pg.font.SysFont("liberation_mono", 26, bold=True)
font_title = pg.font.SysFont("liberation_mono", 42, bold=True)

font_caption = pg.font.SysFont("liberation_sans", 13, bold=True)
font_option  = pg.font.SysFont("liberation_sans", 24)

WHITE = (255, 255, 255)
BLUE  = (110, 170, 255)

STATE_MENUS = {
    0: {
        "title":   "PAUSA",
        "options": ["Continuar", "Salir"],
    },
    1: {
        "title":   "PAUSA",
        "options": ["Continuar", "Salir"],
    },
}


def _render_tracked(fnt, text, color, tracking=2):
    """Renderiza texto con espaciado entre letras."""
    glyphs = [fnt.render(ch, True, color) for ch in text]
    if not glyphs:
        return pg.Surface((1, 1), pg.SRCALPHA)

    w = sum(g.get_width() for g in glyphs) + tracking * (len(glyphs) - 1)
    surf = pg.Surface((w, fnt.get_height()), pg.SRCALPHA)

    x = 0
    for g in glyphs:
        surf.blit(g, (x, 0))
        x += g.get_width() + tracking
    return surf


def pause_menu(screen, background=None, selected=0, state=0):

    sw, sh = screen.get_width(), screen.get_height()


    if background:
        screen.blit(background, (0, 0))
        overlay = pg.Surface((sw, sh), pg.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))


    menu = STATE_MENUS.get(state, STATE_MENUS[0])
    title_text = menu["title"]
    opciones   = menu["options"]
    n          = len(opciones)


    state = max(0, min(state, n - 1))


    title_h   = font_caption.get_height()
    gap_title = 26
    opt_h     = 40
    gap_opt   = 4

    total_h = title_h + gap_title + n * opt_h + (n - 1) * gap_opt
    top     = (sh - total_h) // 2


    title = _render_tracked(font_caption, title_text, (170, 170, 170), 4)
    screen.blit(title, title.get_rect(midtop=(sw // 2, top)))


    start_y = top + title_h + gap_title

    for i, texto in enumerate(opciones):
        is_selected = (i == state)
        color = (255, 255, 255) if is_selected else (110, 110, 110)

        surf = font_option.render(texto, True, color)
        rect = surf.get_rect(
            center=(sw // 2, start_y + i * (opt_h + gap_opt) + opt_h // 2)
        )
        screen.blit(surf, rect)

        if is_selected:

            underline = pg.Rect(
                rect.left,
                rect.bottom + 4,
                rect.width,
                2,
            )
            pg.draw.rect(screen, BLUE, underline, border_radius=1)



    return n

if __name__ == "__main__":
    pass
