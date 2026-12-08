import sys_config

def add_physics(x, y, gravity, factor=1.0):

    gravity += sys_config.gravity_force * factor
    y += gravity * factor
    return x, y, gravity

if __name__ == "__main__":
    pass
