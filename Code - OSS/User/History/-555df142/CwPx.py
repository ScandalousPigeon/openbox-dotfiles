import piece

class Pawn(piece.Piece):
    def __init__(self, colour, square):
        super().__init__(colour, square)
        self._has_moved = False