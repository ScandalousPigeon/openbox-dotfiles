from .piece import Piece

class King(Piece):
    def __init__(self, colour, square):
        super().__init__(colour, square)
        self._has_moved = False # for castling

    def legal_moves(self, board):
        """
        Return a list of valid destination squares for this King.
        
        Returns:
            (list): a list of valid destination squares.
        """
        valid = []
        # convert 'e4' → file=4, rank=3 (0-indexed)
        # square that our bishop is on
        file0 = ord(self.square[0]) - ord('a')
        rank0 = int(self.square[1]) - 1

        # check castling rights
        if not self._has_moved:
            if self.colour == "white":
                a1 = board.position[7][0]
                b1 = board.position[7][1]
                c1 = board.position[7][2]
                d1 = board.position[7][3]
                
                if b1 == c1 == d1 == None and isinstance(a1, Rook):
                    if not Rook._has_moved:
                        valid.append("O-O-O")
                
                f1 = board.position[7][5]
                g1 = board.position[7][6]
                h1 = board.position[7][7]

                if f1 == g1 == None and isinstance(h1, Rook):
                    if not Rook._has_moved:
                        valid.append("O-O")

            if self.colour == "black":
                pass
        # direction vector for every direction (order doesn't matter)
        for df, dr in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]:
            f, r = file0 + df, rank0 + dr
            sq = f"{chr(f + ord('a'))}{r + 1}"
            if 0 <= f < 8 and 0 <= r < 8 and sq not in board.attacked_squares():
                occupant = board.position[f][r]
                if occupant:
                    # capture or blocked
                    if occupant.colour != self.colour:
                        valid.append(f"x{sq}")
                    break
                valid.append(sq)
        
        valid.sort()

        return ["K" + mv for mv in valid]