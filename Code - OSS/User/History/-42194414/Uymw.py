class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Line:
    def __init__(self, start: Point, end: Point):
        self.start = start
        self.end = end

    def draw(self, canvas, fill_colour):
        canvas.create_line(
            x1, y1, x2, y2, fill=fill_colour, width=2
        )

