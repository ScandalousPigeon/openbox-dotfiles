import piece

class Knight(piece.Piece):
    def __init__(self, colour, square):
        super().__init__(colour, square)

    def legal_moves(self, position):
        """
        Given a position, return a list of valid destination squares for this Knight.

        Parameters:
            position (Board): a Board instance representing the current position.
        
        Returns:
            (list): a list of valid destination squares.
        """
