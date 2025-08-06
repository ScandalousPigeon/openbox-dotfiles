class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Line:
    def __init__(self, start: Point, poendint2: Point):
        self.point1 = point1
        self.point2 = point2

    def draw(self, canvas, fill_colour):
        canvas.create_line(
            x1, y1, x2, y2, fill=fill_colour, width=2
        )

