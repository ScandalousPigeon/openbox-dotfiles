from abc import ABC, abstractmethod

class Piece:
    def __init__(self, colour, square):
        self.colour = colour
        self.square = square
    
    @abstractmethod
    def legal_moves(self, board):
        """
        Given a position, return a list of valid destination squares for this piece.
        """
        pass