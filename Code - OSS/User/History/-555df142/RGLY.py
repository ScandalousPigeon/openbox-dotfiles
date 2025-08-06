from .piece import Piece
from string import ascii_lowercase

class Pawn(Piece):
    def __init__(self, colour, square):
        super().__init__(colour, square)
        self._has_moved = False # en passant

    def legal_moves(self, board):
        """
        Given a position, return a list of valid destination squares for this Pawn.

        Parameters:
            position (Board): a Board instance representing the current position.
        
        Returns:
            (list): a list of valid destination squares.
        """
        valid = []
        # convert 'e4' → file=4, rank=3 (0-indexed)
        # square that our bishop is on
        file0 = ord(self.square[0]) - ord('a')
        rank0 = int(self.square[1]) - 1
        left_file, right_file = chr(ord(self.square[0]) - 1), chr(ord(self.square[1]) + 1)
        if left_file not in ascii_lowercase:
            left_file = None
        if right_file not in ascii_lowercase:
            right_file = None

        if rank0 == "1" and self.colour == "black":
            valid.extend(self.square[0] + f"1={piece}" for piece in "BNQR")
            # checking if you can take and promote
            # (maybe your pawn is on d7 and an enemy piece is on e8)
            
        if self.colour == "white":
            # +- isn't flipped here because we are dealing directly with self.square

            valid.append(self.square[0] + f"{str(int(self.square[1]) + 1)}")
            if not self._has_moved:
                valid.append(self.square[0] + f"{str(int(self.square[1]) + 2)}")
            return valid
                
        if self.colour == "black":
            valid.append(self.square[0] + f"{str(int(self.square[1]) - 1)}")
            if not self._has_moved:
                valid.append(self.square[0] + f"{str(int(self.square[1]) - 2)}")
            return valid

        