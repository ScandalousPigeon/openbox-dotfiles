from . import Pawn, Rook, Knight, Bishop, King, Queen

class Board:
    def __init__(self):
        """
        Initialises an empty board. None will be used for empty squares.
        """
        self.position = [[None for column in range(8)] for row in range(8)]

    def __eq__(self, other):
        """
        Determine if this object is equal to another.

        Two Board instances are equal if they:
            - are instances of the same class
            - have the same position

        Args:
            (object) other: an object to compare to.
        
        Returns
            bool: True if the objects are equal, else False.
        """
        return isinstance(other, Board) and type(self) == type(other) and self.position == other.position

    def setup_board(self):
        """
        Resets the board to its starting position.

        Does not return anything.
        """
        self.position = [
            [Rook("black", "a8", False), Knight("black", "b8", True), Bishop("black", "c8", True), Queen("black", "d8", True), 
             King("black", "e8", True), Bishop("black", "f8", True), Knight("black", "g8", True), Rook("black", "h8", False)],
            [Pawn("black", f"{letter}7", True) for letter in "abcdefgh"],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [Pawn("white", f"{letter}2", True) for letter in "abcdefgh"],
            [Rook("white", "a1", False), Knight("white", "b1", True), Bishop("white", "c1", True), Queen("white", "d1", True), 
             King("white", "e1", True), Bishop("white", "f1", True), Knight("white", "g1", True), Rook("white", "h1", False)]
        ]

    def all_legal_moves(self):
        """
        Returns a list of all possible legal moves.

        Returns:
            list: a list of every legal move.
        """
        return []

    def make_a_move(self, move):
        pass

    def attacked_squares(self):
        """
        Helper function for the King to find its legal moves.

        Returns a list of squares attacked by another piece.
        """
        attacked = []
        for r in self.position:
            for f in rank:
                if f:
                    attacked.append(f.legal_moves(self.position))

        attacked.sort()
        
        return set(attacked)

    def display(self):
        print(self.position)