import pygame as pg

# No se usa
def update_position(obj, x, y):
    obj.x = x
    obj.y = y


# Save hitboxes
hitboxes = {}


def add_hitbox(name, x, y, w, h):
    hitboxes[name] = pg.Rect(x, y, w, h)



def detect_collisions(name):
    if name not in hitboxes:
        return []
    rect = hitboxes[name]
    return [
        other
        for other, other_rect in hitboxes.items()
        if other != name and rect.colliderect(other_rect)
    ]

if __name__ == "__main__":
    pass
