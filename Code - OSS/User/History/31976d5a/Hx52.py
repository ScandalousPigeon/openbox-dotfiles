from abc import ABC, abstractmethod

class Piece:
    def __init__(self, colour, square):
        """
        Colour (string): either "white" or "black".
        Square (string): what square this piece is currently on.
        """
        if self.colour not in ["white", "black"]:
            raise ValueError("Invalid colour, it must be white or black")
        self.colour = colour
        self.square = square
    
    @abstractmethod
    def legal_moves(self, board):
        """
        Given a position, return a list of valid destination squares for this piece.
        """
        pass

    def __repr__(self):
        return f"{self.colour} {self.__class__.__name__} at {self.square}"