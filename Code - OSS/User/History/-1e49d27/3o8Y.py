from .piece import Piece

class Knight(Piece):
    KNIGHT_OFFSETS: tuple[tuple[int, int], ...] = (
        
    )
    def __init__(self, colour, square):
        super().__init__(colour, square)

    def legal_moves(self, board):
        """
        Return a list of valid destination squares for this Knight.
        
        Returns:
            (list): a list of valid destination squares.
        """
        valid = []
        # convert 'e4' → file=4, rank=3 (0-indexed)
        # square that our rook is on
        file0 = ord(self.square[0]) - ord('a')
        rank0 = int(self.square[1]) - 1

        # step vectors for N, S, E, W
        for df, dr in [( 2,  1), ( 2, -1), (-2,  1), (-2, -1), ( 1,  2), ( 1, -2), (-1,  2), (-1, -2)]:
            if not (0 <= df < 8 and 0 <= dr < 8):
                continue
            sq = f"{chr(df + ord('a'))}{dr + 1}"
            occupant = board.position[df][dr]
            if occupant:
                # capture or blocked
                if occupant.colour != self.colour:
                    valid.append(f"x{sq}")
                break
            valid.append(sq)
        
        valid.sort()

        return ["N" + mv for mv in valid]