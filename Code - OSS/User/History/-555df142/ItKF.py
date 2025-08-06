from .piece import Piece

class Pawn(Piece):
    def __init__(self, colour, square):
        super().__init__(colour, square)
        self._has_moved = False # en passant

    def legal_moves(self, position):
        """
        Given a position, return a list of valid destination squares for this Pawn.

        Parameters:
            position (Board): a Board instance representing the current position.
        
        Returns:
            (list): a list of valid destination squares.
        """
        pass