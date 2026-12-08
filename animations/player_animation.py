import pygame as pg
from pathlib import Path

_RESOURCES = Path(__file__).resolve().parents[1] / "resources" / "player"

SHEETS = {
    "run": ("run_sprite.png", 4, 3),
    "walk": ("walk_sprite.png", 3, 3),
    "jump": ("jump_sprite.png", 4, 3),
}

WALK_FRAME_MS = 110
RUN_FRAME_MS = 80
JUMP_FRAME_MS = 60


def _crop(surface):
    rect = surface.get_bounding_rect(min_alpha=8)
    if rect.width == 0 or rect.height == 0:
        return surface.copy()
    return surface.subsurface(rect).copy()


def _load_frames(filename, cols, rows):
    path = _RESOURCES / filename
    sheet = pg.image.load(str(path)).convert_alpha()
    fw, fh = sheet.get_width() // cols, sheet.get_height() // rows

    return [
        [
            _crop(sheet.subsurface(pg.Rect(c * fw, r * fh, fw, fh)))
            for c in range(cols)
        ]
        for r in range(rows)
    ]


def _scale(frames, target_height):
    """Escala una lista de frames usando la altura máxima como referencia."""
    reference = max(f.get_height() for f in frames)
    if reference == 0:
        return frames
    scale = target_height / reference
    return [
        f if scale == 1 else pg.transform.smoothscale(
            f, (max(1, round(f.get_width() * scale)), max(1, round(f.get_height() * scale)))
        )
        for f in frames
    ]


class PlayerAnimation:
    MOVEMENT_ROW = 0

    def __init__(self, psize, idle_img=None):
        self.psize = psize

        run = _load_frames(*SHEETS["run"])
        walk = _load_frames(*SHEETS["walk"])
        jump = _load_frames(*SHEETS["jump"])

        # Solo la fila de movimiento define la escala.
        self.run_frames = _scale(run[self.MOVEMENT_ROW], psize)
        self.walk_frames = _scale(walk[self.MOVEMENT_ROW], psize)
        self._fallback_idle_frames = _scale(walk[2], psize)

        # El salto ocupa las tres filas en orden: despegue, subida, caída.
        self.jump_frames = _scale([f for row in jump for f in row], psize)

        if idle_img is not None:
            idle = _crop(idle_img)
            self.idle_frame = _scale([idle], psize)[0]
        else:
            self.idle_frame = None

        self.frame_index = 0
        self.timer = 0.0
        self.frame_duration = WALK_FRAME_MS
        self.facing_right = True
        self.moving = False
        self.running = False
        self.jumping = False
        self.jump_frame_index = 0
        self.jump_timer = 0.0
        self._last_time = pg.time.get_ticks()

    def update(self, moving, running, direction, jumping=False):
        if direction == "RIGHT":
            self.facing_right = True
        elif direction == "LEFT":
            self.facing_right = False

        self.moving = bool(moving)
        self.running = bool(running) and self.moving

        now = pg.time.get_ticks()
        dt = now - self._last_time
        self._last_time = now

        if jumping:
            if not self.jumping:
                self.jump_frame_index = 0
                self.jump_timer = 0.0
            self.jumping = True
            self.jump_timer += dt
            while (
                self.jump_timer >= JUMP_FRAME_MS
                and self.jump_frame_index < len(self.jump_frames) - 1
            ):
                self.jump_timer -= JUMP_FRAME_MS
                self.jump_frame_index += 1
            return

        self.jumping = False
        self.jump_frame_index = 0
        self.jump_timer = 0.0

        if not self.moving:
            self.frame_index = 0
            self.timer = 0.0
            return

        self.frame_duration = RUN_FRAME_MS if self.running else WALK_FRAME_MS
        self.timer += dt
        if self.timer >= self.frame_duration:
            steps = int(self.timer // self.frame_duration)
            self.timer %= self.frame_duration
            self.frame_index = (self.frame_index + steps) % len(self.current_frames())

    def current_frames(self):
        return self.run_frames if self.running else self.walk_frames

    def _oriented(self, frame):
        return frame if self.facing_right else pg.transform.flip(frame, True, False)

    def image(self):
        if self.jumping and self.jump_frames:
            return self._oriented(self.jump_frames[self.jump_frame_index % len(self.jump_frames)])

        if not self.moving:
            if self.idle_frame is not None:
                return self._oriented(self.idle_frame)
            frames = self._fallback_idle_frames
        else:
            frames = self.current_frames()

        return self._oriented(frames[self.frame_index % len(frames)])

if __name__ == "__main__":
    pass
