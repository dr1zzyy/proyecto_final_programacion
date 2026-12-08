import json

def read(route:str = ""):
    with open(route, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data

def read_default_map_config(route:str = "default_map.json"):
    map = read(route)
    config = map["config"]

    lava = config["lava"]
    lava_color = config["lava_color"]
    speed = config["speed"]

    return lava,lava_color,speed

if __name__ == "__main__":
    pass
