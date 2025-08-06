from .piece import Piece

class King(Piece):
    def __init__(self, colour, square):
        super().__init__(colour, square)
        self.has_moved = False # for castling

    def legal_moves(self, board):
        """
        Return a list of valid destination squares for this King.
        
        Returns:
            (list): a list of valid destination squares.
        """
        valid_squares = []
        

        # check if you can castle
        if self.colour == "white" and self.square == "e1" and self.has_moved == False:
            pass

        return sorted(valid_squares)