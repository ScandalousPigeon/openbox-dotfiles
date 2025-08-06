from chess.pieces import Pawn, Rook, Knight, Bishop, King, Queen

class Board:
    def __init__(self):
        self.board = [
            [],
            [],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [],
            []
        ]

    def update(self, move):
        pass