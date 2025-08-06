from . import Pawn, Rook, Knight, Bishop, King, Queen

class Board:
    def __init__(self):
        """
        Initialises the starting position. None will be used for empty squares.
        """
        self.position = [
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None]
        ]

    def setup_board(self):
        self.position = [
            [Rook("black", "a8"), Knight("black", "b8"), Bishop("black", "c8"), Queen("black", "d8"), 
             King("black", "e8"), Bishop("black", "f8"), Knight("black", "g8"), Rook("black", "h8")],
            [Pawn("black", f"{letter}7") for letter in "abcdefgh"],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [Pawn("white", f"{letter}2") for letter in "abcdefgh"],
            [Rook("white", "a1"), Knight("white", "b1"), Bishop("white", "c1"), Queen("white", "d1"), 
             King("white", "e1"), Bishop("white", "f1"), Knight("white", "g1"), Rook("white", "h1")]
        ]

    def update(self, move):
        pass

    def display(self):
        print(self.position)