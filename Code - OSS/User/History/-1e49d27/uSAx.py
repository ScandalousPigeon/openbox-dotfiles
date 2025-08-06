from .piece import Piece

class Knight(Piece):
    def __init__(self, colour, square):
        super().__init__(colour, square)

    def legal_moves(self, board):
        """
        Return a list of valid destination squares for this Knight.
        
        Returns:
            (list): a list of valid destination squares.
        """
        destinations = []
        up = str(self.square[1]) + 2
        if up <= 8:
            destinations.append()
            destinations.append()
        