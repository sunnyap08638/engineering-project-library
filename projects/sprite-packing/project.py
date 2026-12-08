"""Places ordered sprite rectangles on shelves within a fixed atlas width and reports coordinates and used height."""


def analyze(data):
    width = data["width"]
    if type(width) is not int or width <= 0:
        raise ValueError("invalid atlas width")
    x = y = shelf = 0
    placed = []
    for name, w, h in data["sprites"]:
        if min(w,h) <= 0 or w > width:
            raise ValueError("sprite does not fit")
        if x+w > width:
            x, y, shelf = 0, y+shelf, 0
        placed.append({"name": name, "x": x, "y": y})
        x += w
        shelf = max(shelf,h)
    return {"height": y+shelf, "positions": placed}
