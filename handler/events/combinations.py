import sys as sys
import pygame as pg
import bimo as bm

from collections.abc import Callable
from typing import Any

# Config
import sys_config


# Read key combinations
def read_combinations(
    current: pg.key.ScancodeWrapper,
    expected: list[int] | None = None,
    action: Callable[[], Any] | None = None
)-> bool:
    if not expected:
        return False
    if all(current[key] for key in expected):
        if action is not None:
            action()
        return True

    return False

if __name__ == "__main__":
    pass
