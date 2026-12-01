import json

def read(route:str = ""):
    with open(route, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data
