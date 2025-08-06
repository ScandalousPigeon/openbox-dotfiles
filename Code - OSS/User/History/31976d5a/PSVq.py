from string import ascii_lowercase, digits

class Piece:

    # list of every valid coordinate on the chessboard
    VALID_SQUARES = [f"{file}{rank}" for file in ascii_lowercase[:8] for rank in digits[1:9]]

    def __init__(self, colour, square, protected):
        """
        Colour (string): either "white" or "black".
        Square (string): what square this piece is currently on, must be a coord, e.g. a8.
        """
        # input error handling, we want specific parameters to make our life easier
        if colour not in ["white", "black"]:
            raise ValueError(f"Invalid colour {colour}, it must be white or black.")
        if not isinstance(square, str):
            raise TypeError(f"Square must be a string.")
        if len(square) != 2 or square[0] not in ascii_lowercase or square[1] not in digits:
            raise ValueError("Square must be a coordinate in the form of lowercase letter, number (e.g. e4).")
        self.colour = colour
        self.square = square
        self.protected = protected

    def __eq__(self, other):
        """
        Determine if this object is equal to another.

        Two Piece instances are equal if they:
            - are instances of the same class
            - have the same colour
            - are on the same square
        """
        return isinstance(other, Piece) and self.colour == other.colour and self.square == other.square and type(self) == type(other)
    
    def legal_moves(self, board):
        """
        Given a position, return a list of valid destination squares for this piece.
        """
        pass

    def __repr__(self):
        return f"{self.colour[0]}{self.colour[1:]} {self.__class__.__name__} at {self.square}"