from .piece import Piece

class Bishop(Piece):
    def __init__(self, colour, square):
        super().__init__(colour, square)

    def legal_moves(self):
        """
        Return a list of valid destination squares for this Bishop.
        
        Returns:
            (list): a list of valid destination squares.
        """
        destinations = []
        
        