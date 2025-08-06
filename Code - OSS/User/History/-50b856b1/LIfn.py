from .piece import Piece

class King(Piece):
    def __init__(self, colour, square):
        super().__init__(colour, square)
        self.has_moved = False # for castling

    def legal_moves(self, board):
        """
        Return a list of valid destination squares for this King.
        
        Returns:
            (list): a list of valid destination squares.
        """
        valid_squares = []
        current_square = self.square
        # north east
        while 96 <= ord(current_square[0]) <= 104 and 1 <= int(current_square[1]) <= 8:
            if current_square != self.square:
                valid_sqaures.append(current_square)
            current_square = f"{chr(ord(current_square[0]) + 1)}{int(current_square[1]) + 1}"
            
        current_square = self.square
        # north west
        while 96 <= ord(current_square[0]) <= 104 and 1 <= int(current_square[1]) <= 8:
            if current_square != self.square:
                valid_sqaures.append(current_square)
            current_square = f"{chr(ord(current_square[0]) + 1)}{int(current_square[1]) - 1}"

        current_square = self.square
        # south east
        while 96 <= ord(current_square[0]) <= 104 and 1 <= int(current_square[1]) <= 8:
            if current_square != self.square:
                valid_sqaures.append(current_square)
            current_square = f"{chr(ord(current_square[0]) - 1)}{int(current_square[1]) + 1}"

        current_square = self.square
        # south west
        while 96 <= ord(current_square[0]) <= 104 and 1 <= int(current_square[1]) <= 8:
            if current_square != self.square:
                valid_sqaures.append(current_square)
            current_square = f"{chr(ord(current_square[0]) - 1)}{int(current_square[1]) - 1}"

        # check if you can castle
        if self.colour == "white" and self.square == "e1" and self.has_moved == False:
            pass

        return sorted(valid_squares)