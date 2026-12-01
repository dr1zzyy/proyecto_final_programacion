import sys_config

def add_physics(x, y, gravity):

    gravity += sys_config.gravity_force
    y += gravity
    return x, y, gravity
