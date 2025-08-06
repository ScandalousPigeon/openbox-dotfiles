from .piece import Piece

class King(Piece):
    def __init__(self, colour, square):
        super().__init__(colour, square)
        self.has_moved = False # for castling

    def legal_moves(self):
        """
        Return a list of valid destination squares for this King.
        
        Returns:
            (list): a list of valid destination squares.
        """
        valid_squares = []
        current_square = self.square
        # top left
        while 96 <= ord(current_square[0]) <= 104:
            valid_squares.append()
        
        