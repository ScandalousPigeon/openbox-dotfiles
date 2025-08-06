from chess.pieces import Pawn, Rook, Knight, Bishop, King, Queen

class Board:
    def __init__(self):
        self.board = [
            [],
            [Pawn("black", f"{letter}7") for letter in "abcdefgh"],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [Pawn("white", f"{letter}2") for letter in "abcdefgh"],
            [Rook("white", "a1"), Knight("white", "b1"), Bishop("white", "c1"), Queen("white", "d1"), King("white", "e1"), Bishop("white", "f1"), Knight("white", "g1"), Rook("white", "h1")]
        ]

    def update(self, move):
        pass