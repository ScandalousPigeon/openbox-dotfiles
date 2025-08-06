from chess.pieces import Pawn, Rook, Knight, Bishop, King, Queen

class Board:
    def __init__(self):
        self.board = [
            [],
            [Pawn(Black, f"{letter}7") for letter in "abcdefgh"],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [Pawn(White, f"{letter}2") for letter in "abcdefgh"],
            [Rook()]
        ]

    def update(self, move):
        pass