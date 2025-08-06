from .piece import Piece

class Bishop(Piece):
    def __init__(self, colour, square):
        super().__init__(colour, square)

    def legal_moves(self, board):
        """
        Return a list of valid destination squares for this Bishop.

        Parameters:
            board (Board): a Board object representing the current position.
        
        Returns:
            (list): a list of legal moves, in proper notation.
            Example: [Bb2, Bc3, Bxd4]
        """
        valid = []
        # convert 'e4' → file=4, rank=3 (0-indexed)
        # square that our bishop is on
        file0 = ord(self.square[0]) - ord('a')
        rank0 = int(self.square[1]) - 1

        # step vectors for NE, NW, SE, SW
        for df, dr in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
            # start one step from this Bishop's square
            f, r = file0 + df, rank0 + dr
            while 0 <= f < 8 and 0 <= r < 8:
                sq = f"{chr(f + ord('a'))}{r + 1}"
                occupant = board.position[f][r]
                if occupant:
                    # capture or blocked
                    if occupant.colour != self.colour:
                        valid.append(f"x{sq}")
                    else:
                        # add logic for protected piece
                        break
                valid.append(sq)
                f += df
                r += dr

        valid.sort()

        return ["B" + mv for mv in valid]