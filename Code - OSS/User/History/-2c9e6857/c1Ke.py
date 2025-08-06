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
        valid_moves = []
        current_square = self.square
        # north east
        while 96 <= ord(current_square[0]) <= 104 and 1 <= int(current_square[1]) <= 8:
            if current_square != self.square:
                valid_moves.append(current_square)
            occupant = board.position[ord(current_square[0]) - 97][int(current_square[1]) - 1]
            current_square = f"{chr(ord(current_square[0]) + 1)}{int(current_square[1]) + 1}"
            if occupant:
                if occupant.colour == self.colour:
                    break
                else:
                    valid_moves.append("x" + current_square)
                    break
            
        current_square = self.square
        # north west
        while 96 <= ord(current_square[0]) <= 104 and 1 <= int(current_square[1]) <= 8:
            if current_square != self.square:
                valid_moves.append(current_square)
            current_square = f"{chr(ord(current_square[0]) + 1)}{int(current_square[1]) - 1}"
            if occupant:
                if occupant.colour == self.colour:
                    break
                else:
                    valid_moves.append("x" + current_square)
                    break

        current_square = self.square
        # south east
        while 96 <= ord(current_square[0]) <= 104 and 1 <= int(current_square[1]) <= 8:
            if current_square != self.square:
                valid_moves.append(current_square)
            current_square = f"{chr(ord(current_square[0]) - 1)}{int(current_square[1]) + 1}"
            if occupant:
                if occupant.colour == self.colour:
                    break
                else:
                    valid_moves.append("x" + current_square)
                    break

        current_square = self.square
        # south west
        while 96 <= ord(current_square[0]) <= 104 and 1 <= int(current_square[1]) <= 8:
            if current_square != self.square:
                valid_moves.append(current_square)
            current_square = f"{chr(ord(current_square[0]) - 1)}{int(current_square[1]) - 1}"
            if occupant:
                if occupant.colour == self.colour:
                    break
                else:
                    valid_moves.append("x" + current_square)
                    break
        
        return sorted(["B" + move for move in valid_moves])