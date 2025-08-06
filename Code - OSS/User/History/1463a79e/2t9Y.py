from .piece import Piece

class Queen(Piece):
    def __init__(self, colour, square, protected):
        super().__init__(colour, square, protected)

    def legal_moves(self, board):
        """
        Return a list of valid destination squares for this Knight.
        
        Returns:
            (list): a list of valid destination squares.
        """
        valid = []
        # convert 'e4' → file=4, rank=3 (0-indexed)
        # square that our bishop is on
        file0 = ord(self.square[0]) - ord('a')
        rank0 = int(self.square[1]) - 1
        
        # step vectors for every direction (order doesn't matter)
        for df, dr in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]:
            # start one step from this Queen's square
            f, r = file0 + df, rank0 + dr
            while 0 <= f < 8 and 0 <= r < 8:
                sq = f"{chr(f + ord('a'))}{r + 1}"
                occupant = board.position[f][r]
                if occupant:
                    # capture or blocked
                    if occupant.colour != self.colour:
                        valid.append(f"x{sq}")
                    break
                valid.append(sq)
                f += df
                r += dr

        valid.sort()

        return ["Q" + mv for mv in valid]